"""
シンプルなユーザーID取得テスト
Webhookの設定が複雑な場合の代替手段
"""
import os
from dotenv import load_dotenv

def simple_user_id_test():
    """シンプルなユーザーID取得テスト"""
    
    print("🔧 シンプルなユーザーID取得テスト")
    print("=" * 50)
    
    print("📱 方法1: チャンネル設定の確認")
    print("1. LINE Developers Consoleにアクセス")
    print("2. 作成したチャンネルをクリック")
    print("3. '基本設定' タブをクリック")
    print("4. チャンネル情報を確認")
    print("5. QRコードが表示されているか確認")
    
    print("\n📱 方法2: 友達追加の確認")
    print("1. スマートフォンでLINE公式アカウントを開く")
    print("2. 友達追加が完了しているか確認")
    print("3. 何かメッセージを送信")
    print("4. 送信後、LINE Developers Consoleで確認")
    
    print("\n📱 方法3: 別の画面で確認")
    print("1. LINE Developers Consoleの別のタブを確認")
    print("2. 'Messaging API' タブ以外も確認")
    print("3. ページを下にスクロール")
    print("4. メッセージログが表示される場所を探す")
    
    print("\n📱 方法4: チャンネル再作成")
    print("1. 現在のチャンネルを削除（必要に応じて）")
    print("2. 新しい 'Messaging API' チャンネルを作成")
    print("3. 正しい設定で作成し直す")
    
    print("\n💡 重要なポイント:")
    print("- 画面構成は変更されることがあります")
    print("- 別の場所にメッセージログが表示される可能性があります")
    print("- チャンネル設定を確認することが重要です")
    
    print("\n🔧 次のステップ:")
    print("1. 上記の方法を試す")
    print("2. それでも解決しない場合は、チャンネルを再作成")
    print("3. 正しい設定で作成し直す")

if __name__ == "__main__":
    simple_user_id_test()
