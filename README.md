# E2EE 加密聊天室

## 本地執行方式
1. 安裝套件：`pip install -r requirements.txt`
2. 啟動伺服器：`python app.py`
3. 打開瀏覽器前往 `http://127.0.0.1:5000`

## 免費部署至 Render
1. 將此資料夾內的檔案上傳至 GitHub Repository。
2. 登入 Render.com -> New + -> Web Service -> 連接該 Repository。
3. Build Command：`pip install -r requirements.txt`
4. Start Command：`gunicorn --worker-class eventlet -w 1 app:app`
