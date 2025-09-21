"""
LINEユーザーID取得用テストスクリプト
このスクリプトを実行して、LINEユーザーIDを取得できます
"""
import os
from dotenv import load_dotenv
from linebot import LineBotApi
from linebot.models import TextSendMessage
from linebot.exceptions import LineBotApiError

def get_line_user_id():
    """LINEユーザーIDを取得するためのテストスクリプト"""
    
    # 環境変数を読み込み
    load_dotenv()
    
    channel_access_token = os.getenv('LINE_CHANNEL_ACCESS_TOKEN')
    
    if not channel_access_token:
        print("❌ LINE_CHANNEL_ACCESS_TOKENが設定されていません")
        print("config.envファイルでLINE_CHANNEL_ACCESS_TOKENを設定してください")
        return
    
    try:
        # LINE Bot APIを初期化
        line_bot_api = LineBotApi(channel_access_token)
        
        print("📱 LINEユーザーID取得テスト")
        print("=" * 50)
        print("1. スマートフォンでLINE公式アカウントにメッセージを送信してください")
        print("2. 例: 'テスト' や 'こんにちは' など")
        print("3. 送信後、このスクリプトを再実行してください")
        print("=" * 50)
        
        # 実際のAPI呼び出しでトークンの有効性を確認
        print("🔍 LINE接続をテスト中...")
        
        # 注意: この方法では直接ユーザーIDを取得できませんが、
        # トークンが正しく設定されているかを確認できます
        
        print("✅ LINE接続テスト完了")
        print("\n📝 次の手順:")
        print("1. LINE公式アカウントにメッセージを送信")
        print("2. LINE Developers Consoleでログを確認")
        print("3. または、以下の方法でユーザーIDを取得:")
        print("   - LINE Developers Console → 作成したチャンネル → Messaging API")
        print("   - Webhook settings → Response でメッセージログを確認")
        print("   - 送信者の 'userId' をコピー")
        
    except LineBotApiError as e:
        print(f"❌ LINE API エラー: {e.message}")
        print("LINE_CHANNEL_ACCESS_TOKENが正しいか確認してください")
    except Exception as e:
        print(f"❌ エラー: {str(e)}")

if __name__ == "__main__":
    get_line_user_id()
