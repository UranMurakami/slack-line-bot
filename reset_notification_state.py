"""
通知状態リセットスクリプト
状態ファイルをクリアして新しいメッセージを送信可能にする
"""
import os

def reset_notification_state():
    """通知状態をリセット"""
    
    print("🔄 通知状態リセット")
    print("=" * 30)
    
    state_file = "notification_state.json"
    
    if os.path.exists(state_file):
        try:
            os.remove(state_file)
            print("✅ 状態ファイルを削除しました")
            print("新しいメッセージが送信されるようになります")
        except Exception as e:
            print(f"❌ 状態ファイル削除エラー: {str(e)}")
    else:
        print("ℹ️  状態ファイルが存在しません")
        print("既にリセット済みです")
    
    print("\n💡 使用方法:")
    print("1. このスクリプトを実行")
    print("2. アプリケーションを再起動")
    print("3. 新しいメッセージが送信されるようになります")

if __name__ == "__main__":
    reset_notification_state()
