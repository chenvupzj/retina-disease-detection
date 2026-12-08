"""Interactive migration: creates a new schema and keeps the SQLite source intact."""
from pathlib import Path
import getpass,json,re,secrets,sqlite3
import mysql.connector
ROOT=Path(__file__).resolve().parent

def main():
    print('將現有專題資料搬到 MySQL；不會刪除 SQLite 或覆蓋既有資料庫。')
    host=input('MySQL 主機 [127.0.0.1]：').strip() or '127.0.0.1'
    port=int(input('連接埠 [3306]：').strip() or '3306')
    user=input('管理員帳號 [root]：').strip() or 'root'
    password=getpass.getpass('MySQL 管理員密碼（輸入時不顯示）：')
    admin=mysql.connector.connect(host=host,port=port,user=user,password=password,connection_timeout=5)
    cur=admin.cursor()
    name='retina_project_'+secrets.token_hex(4)
    cur.execute(f'CREATE DATABASE `{name}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci')
    cur.execute(f'USE `{name}`')
    print('建立專用資料庫：',name)
    cur.execute('SET FOREIGN_KEY_CHECKS=0')
    sql=(ROOT/'0823.sql').read_text()
    tables=re.findall(r'CREATE TABLE `([^`]+)` \((.*?)\) ENGINE[^;]+;',sql,re.S)
    source=sqlite3.connect(ROOT/'data/project.sqlite3')
    counts={}
    try:
        for table,body in tables:
            cur.execute(f'CREATE TABLE `{table}` ({body}) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4')
        for table,_ in tables:
            rows=source.execute(f'SELECT * FROM `{table}`').fetchall()
            if rows:
                slots=','.join(['%s']*len(rows[0]))
                cur.executemany(f'INSERT INTO `{table}` VALUES ({slots})',rows)
            cur.execute(f'SELECT COUNT(*) FROM `{table}`')
            assert cur.fetchone()[0]==len(rows),table+' 筆數不符'
            counts[table]=len(rows)
        admin.commit()
        cur.execute('SET FOREIGN_KEY_CHECKS=1')
        # Dedicated app account: no global privileges and no stored administrator password.
        app_user='retina_'+secrets.token_hex(4)
        app_password=secrets.token_urlsafe(28)
        cur.execute('CREATE USER %s@\'localhost\' IDENTIFIED BY %s',(app_user,app_password))
        cur.execute(f'GRANT SELECT,INSERT,UPDATE,DELETE ON `{name}`.* TO %s@\'localhost\'',(app_user,))
        cfg=dict(host=host,port=port,user=app_user,password=app_password,database=name)
        probe=mysql.connector.connect(**cfg,connection_timeout=5)
        probe.close()
        target=ROOT/'data/mysql.json'
        temp=target.with_suffix('.tmp')
        temp.write_text(json.dumps(cfg,ensure_ascii=False,indent=2));temp.chmod(0o600);temp.replace(target)
        print('資料已核對，系統已切換為 MySQL：',counts)
        print('MySQL Workbench：Host =',host,'Port =',port,'Schema =',name)
        print('Workbench 可用你原本的管理員帳號連線。')
    except Exception:
        admin.rollback()
        print('設定未完成，系統仍維持先前設定。新建資料庫保留供檢查：',name)
        raise
    finally:
        source.close();cur.close();admin.close()

if __name__=='__main__':
    try:main()
    except Exception as exc:
        print('設定未完成：',exc)
        print('請先啟動 MySQL Server，確認帳號密碼後重試。')
    input('按 Enter 關閉。')
