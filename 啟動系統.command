#!/bin/zsh
cd "${0:A:h}"
mkdir -p logs
export TF_CPP_MIN_LOG_LEVEL=2
export QT_QPA_PLATFORM_PLUGIN_PATH="$PWD/.venv/lib/python3.14/site-packages/PyQt5/Qt5/plugins/platforms"
export QT_SCALE_FACTOR=0.65
./.venv/bin/python launcher.py >> logs/啟動紀錄.log 2>&1
if [ $? -ne 0 ]; then
  echo "啟動遇到問題，請將 logs 資料夾中的啟動紀錄交給我檢查。"
  read "?按 Enter 關閉"
fi
