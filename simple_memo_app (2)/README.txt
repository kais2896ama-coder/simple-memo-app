かんたんメモ帳アプリ

【起動方法】
1. Python 3をインストール
2. このフォルダでターミナルを開く
3. 次のコマンドを実行

   python -m venv venv

Windows:
   venv\Scripts\activate

Mac:
   source venv/bin/activate

4. 必要なライブラリをインストール
   pip install -r requirements.txt

5. アプリを起動
   python app.py

6. ブラウザで次のURLを開く
   http://127.0.0.1:5000

【機能】
・メモの追加
・SQLiteデータベースへの保存
・保存したメモの一覧表示
・メモの削除

【公開について】
このアプリはサーバーサイドで動作します。
提出用の公開URLを取得するには、Renderなどのホスティングサービスへ
このフォルダの内容をアップロードしてデプロイする必要があります。
ローカル起動用URL（127.0.0.1）は自分のPC以外からアクセスできません。

【Renderで公開する場合】
1. GitHubにこのフォルダ内のファイルをアップロード
2. Renderで New → Web Service を選択
3. GitHubリポジトリを接続
4. Runtime: Python
5. Build Command: pip install -r requirements.txt
6. Start Command: gunicorn app:app
7. Deployを実行
公開完了後に表示される https://...onrender.com が提出用URLです。

※無料プランなどでは一定時間アクセスがないと停止する場合があります。
※無料環境のローカルSQLiteデータは再デプロイ等で消える可能性があります。
