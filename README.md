# Hello v7 World

Mission: 世界最小Web公開

このアプリは、v7 Web搭載版の前に、GitHub と Render の公開手順だけを練習するための超小型Flaskアプリです。

## ローカル起動

```powershell
pip install -r requirements.txt
python app.py
```

ブラウザで開きます。

```text
http://127.0.0.1:5000
```

## Render用設定

```text
Build Command:
pip install -r requirements.txt

Start Command:
gunicorn app:app
```

## 成功条件

Renderで公開されたURLを開いて、

```text
Hello v7 World
```

が表示されれば成功です。
