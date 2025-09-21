"""
修正版LINE Webhook受信サーバー
400 Bad Requestエラーを解決
"""
from flask import Flask, request, jsonify
import json
import os
from dotenv import load_dotenv

app = Flask(__name__)

# 受信したメッセージを保存
received_messages = []

@app.route('/webhook', methods=['POST'])
def webhook():
    """LINE Webhook受信エンドポイント"""
    try:
        # リクエストデータを取得
        data = request.get_json()
        
        print("📨 Webhook受信:")
        print(f"データ: {json.dumps(data, indent=2, ensure_ascii=False)}")
        
        # メッセージイベントを処理
        if 'events' in data:
            for event in data['events']:
                if event['type'] == 'message':
                    message_data = {
                        'type': event['type'],
                        'message': event.get('message', {}),
                        'source': event.get('source', {}),
                        'timestamp': event.get('timestamp', ''),
                        'reply_token': event.get('replyToken', '')
                    }
                    
                    received_messages.append(message_data)
                    
                    # ユーザーIDを表示
                    if 'userId' in event.get('source', {}):
                        user_id = event['source']['userId']
                        print(f"✅ ユーザーID: {user_id}")
                        print(f"📝 メッセージ: {event.get('message', {}).get('text', '')}")
                        
                        # 設定ファイルに保存
                        save_user_id_to_config(user_id)
        
        # 必ず200ステータスを返す
        return jsonify({'status': 'success'}), 200
        
    except Exception as e:
        print(f"❌ エラー: {str(e)}")
        # エラーが発生しても200ステータスを返す
        return jsonify({'status': 'error', 'message': str(e)}), 200

@app.route('/webhook', methods=['GET'])
def webhook_get():
    """GETリクエスト用のエンドポイント"""
    return jsonify({'status': 'webhook endpoint is ready'}), 200

@app.route('/messages', methods=['GET'])
def get_messages():
    """受信したメッセージ一覧を取得"""
    return jsonify({
        'messages': received_messages,
        'count': len(received_messages)
    })

@app.route('/user-id', methods=['GET'])
def get_user_id():
    """最後に受信したユーザーIDを取得"""
    if received_messages:
        last_message = received_messages[-1]
        if 'userId' in last_message.get('source', {}):
            return jsonify({
                'user_id': last_message['source']['userId'],
                'message': last_message.get('message', {}).get('text', ''),
                'timestamp': last_message.get('timestamp', '')
            })
    
    return jsonify({'user_id': None, 'message': 'No messages received'})

def save_user_id_to_config(user_id):
    """ユーザーIDを設定ファイルに保存"""
    try:
        # config.envファイルを読み込み
        config_file = 'config.env'
        if os.path.exists(config_file):
            with open(config_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            
            # LINE_USER_IDを更新
            updated_lines = []
            for line in lines:
                if line.startswith('LINE_USER_ID='):
                    updated_lines.append(f'LINE_USER_ID={user_id}\n')
                else:
                    updated_lines.append(line)
            
            # ファイルに書き込み
            with open(config_file, 'w', encoding='utf-8') as f:
                f.writelines(updated_lines)
            
            print(f"✅ 設定ファイルを更新: {user_id}")
        else:
            print("⚠️  config.envファイルが見つかりません")
            
    except Exception as e:
        print(f"❌ 設定ファイル更新エラー: {str(e)}")

@app.route('/')
def index():
    """メインページ"""
    return """
    <html>
    <head>
        <title>LINE Webhook受信サーバー</title>
        <meta charset="utf-8">
    </head>
    <body>
        <h1>🚀 LINE Webhook受信サーバー</h1>
        <p>このサーバーはLINEのWebhook通知を受信しています。</p>
        
        <h2>📱 使用方法</h2>
        <ol>
            <li>スマートフォンでLINE公式アカウントにメッセージを送信</li>
            <li>受信したメッセージが表示されます</li>
            <li>ユーザーIDが自動的に設定ファイルに保存されます</li>
        </ol>
        
        <h2>🔗 便利なリンク</h2>
        <ul>
            <li><a href="/messages">受信メッセージ一覧</a></li>
            <li><a href="/user-id">ユーザーID取得</a></li>
        </ul>
        
        <h2>📊 統計</h2>
        <p>受信メッセージ数: {}</p>
        
        <h2>🔧 デバッグ情報</h2>
        <p>サーバー状態: 正常動作中</p>
        <p>Webhookエンドポイント: /webhook</p>
    </body>
    </html>
    """.format(len(received_messages))

if __name__ == '__main__':
    print("🚀 修正版LINE Webhook受信サーバーを起動中...")
    print("📱 スマートフォンでLINE公式アカウントにメッセージを送信してください")
    print("🌐 ブラウザで http://localhost:8000 にアクセスできます")
    print("🔧 エラーを修正しました: 必ず200ステータスを返します")
    
    app.run(host='0.0.0.0', port=8000, debug=True)
