"""
JSON以外の形式でのユーザーID取得
テキスト形式やその他の表示形式に対応
"""
import os
from dotenv import load_dotenv

def non_json_user_id():
    """JSON以外の形式でのユーザーID取得"""
    
    print("🔧 JSON以外の形式でのユーザーID取得")
    print("=" * 50)
    
    print("📱 方法1: テキスト形式での確認")
    print("1. LINE Developers Consoleでメッセージログを確認")
    print("2. メッセージログがテキスト形式で表示される場合")
    print("3. ユーザーIDが直接表示される場合")
    print("4. 'U' で始まる文字列を探す")
    
    print("\n📱 方法2: 表示される情報を確認")
    print("1. 送信者名")
    print("2. メッセージ内容")
    print("3. ユーザーID（'U' で始まる文字列）")
    print("4. タイムスタンプ")
    
    print("\n📱 方法3: 別の画面で確認")
    print("1. LINE Developers Consoleの別のタブを確認")
    print("2. 'Messaging API' タブ以外も確認")
    print("3. ページを下にスクロール")
    print("4. メッセージログが表示される場所を探す")
    
    print("\n📱 方法4: チャンネル設定の確認")
    print("1. チャンネル設定を確認")
    print("2. 友達追加が完了しているか確認")
    print("3. メッセージを送信できる状態か確認")
    
    print("\n💡 重要なポイント:")
    print("- 表示形式は変更されることがあります")
    print("- テキスト形式でもユーザーIDは取得できます")
    print("- 'U' で始まる文字列を探すことが重要です")
    
    print("\n🔧 次のステップ:")
    print("1. 上記の方法を試す")
    print("2. それでも解決しない場合は、チャンネルを再作成")
    print("3. 正しい設定で作成し直す")

if __name__ == "__main__":
    non_json_user_id()
