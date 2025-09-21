"""
代替手段: ユーザーID取得方法
Webhookが使えない場合の代替手段
"""
import os
from dotenv import load_dotenv

def alternative_user_id_methods():
    """代替手段でのユーザーID取得方法"""
    
    print("🔄 代替手段: ユーザーID取得方法")
    print("=" * 50)
    
    print("📱 方法1: LINE公式アカウントで直接確認")
    print("1. スマートフォンでLINE公式アカウントを開く")
    print("2. 何かメッセージを送信")
    print("3. 送信後、LINE Developers Consoleで確認")
    print("4. チャンネル → Messaging API → Webhook settings")
    print("5. Response でメッセージログを確認")
    
    print("\n📱 方法2: チャンネル設定の確認")
    print("1. LINE Developers Consoleにアクセス")
    print("2. 作成したチャンネルをクリック")
    print("3. 'Messaging API' タブをクリック")
    print("4. ページを下にスクロール")
    print("5. 'Webhook settings' セクションを探す")
    
    print("\n📱 方法3: チャンネル再作成")
    print("1. 現在のチャンネルを削除（必要に応じて）")
    print("2. 新しい 'Messaging API' チャンネルを作成")
    print("3. 正しい設定で作成し直す")
    
    print("\n📱 方法4: ブラウザの問題解決")
    print("1. ブラウザのキャッシュをクリア")
    print("2. 別のブラウザで試す")
    print("3. プライベートモードで試す")
    print("4. JavaScriptが有効か確認")
    
    print("\n💡 よくある問題:")
    print("- チャンネルタイプが 'Messaging API' ではない")
    print("- チャンネル設定が不完全")
    print("- 権限がない")
    print("- ブラウザの問題")
    
    print("\n🔧 解決策:")
    print("- 正しいチャンネルタイプで作成し直す")
    print("- チャンネル設定を完了させる")
    print("- 管理者権限でログイン")
    print("- ブラウザを更新・キャッシュをクリア")

if __name__ == "__main__":
    alternative_user_id_methods()
