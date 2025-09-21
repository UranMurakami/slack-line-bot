"""
シンプルなLINE接続テスト
ユーザーIDが分からない場合の代替手段
"""
import os
from dotenv import load_dotenv

def simple_line_test():
    """シンプルなLINE接続テスト"""
    
    load_dotenv()
    
    print("🔧 LINE設定確認")
    print("=" * 40)
    
    # 設定値を確認
    channel_access_token = os.getenv('LINE_CHANNEL_ACCESS_TOKEN')
    user_id = os.getenv('LINE_USER_ID')
    
    print(f"Channel Access Token: {'✅ 設定済み' if channel_access_token else '❌ 未設定'}")
    print(f"User ID: {'✅ 設定済み' if user_id else '❌ 未設定'}")
    
    if not channel_access_token:
        print("\n❌ LINE_CHANNEL_ACCESS_TOKENが設定されていません")
        print("config.envファイルで設定してください")
        return
    
    if not user_id or user_id == 'your-line-user-id':
        print("\n⚠️  LINE_USER_IDが設定されていません")
        print("\n📱 ユーザーID取得方法:")
        print("1. LINE公式アカウントにメッセージを送信")
        print("2. LINE Developers Consoleでログを確認")
        print("3. または、以下のURLにアクセス:")
        print("   https://developers.line.biz/console/")
        print("4. 作成したチャンネル → Messaging API → Webhook settings")
        print("5. Response でメッセージログを確認")
        print("6. 送信者の 'userId' をコピー")
        
        print("\n💡 ヒント:")
        print("- Webhook settingsが見つからない場合は、ページを下にスクロールしてください")
        print("- Responseセクションは、メッセージを送信した後に表示されます")
        print("- userIdは 'U' で始まる長い文字列です")
    else:
        print(f"\n✅ 設定完了: {user_id}")
        print("メインアプリケーションを実行できます")

if __name__ == "__main__":
    simple_line_test()
