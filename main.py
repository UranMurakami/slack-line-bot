"""
Slack → LINE 要約通知ツール
メインアプリケーション
"""
import sys
import time
from config import Config
from slack_client import SlackClient
from line_client import LineClient
from notification_manager import NotificationManager

def main():
    """メイン関数"""
    print("🚀 Slack → LINE 要約通知ツールを開始します...")
    
    try:
        # 設定を読み込み
        config = Config()
        config.validate()
        print("✅ 設定読み込み完了")
        
        # クライアントを初期化
        slack_client = SlackClient(config.slack_bot_token)
        line_client = LineClient(config.line_channel_access_token)
        
        # 接続テスト
        print("🔍 接続テスト中...")
        slack_ok = slack_client.test_connection()
        line_ok = line_client.test_connection()
        
        if not slack_ok:
            print("❌ Slack接続に失敗しました")
            return False
        
        if not line_ok:
            print("❌ LINE接続に失敗しました")
            return False
        
        print("✅ 全ての接続テスト完了")
        
        # AI要約機能のテスト
        if config.use_ai_summary:
            print("🤖 AI要約機能をテスト中...")
            from ai_summarizer import AISummarizer
            try:
                ai_summarizer = AISummarizer(config.openai_api_key, config.ai_model)
                ai_ok = ai_summarizer.test_connection()
                if ai_ok:
                    print("✅ AI要約機能テスト完了")
                else:
                    print("⚠️  AI要約機能テストに失敗しましたが、続行します")
            except Exception as e:
                print(f"⚠️  AI要約機能テストエラー: {str(e)}")
                print("従来の要約機能を使用します")
        
        # 通知管理を開始
        notification_manager = NotificationManager(config, slack_client, line_client)
        
        # テストメッセージを送信
        print("📤 テストメッセージを送信中...")
        test_success = notification_manager.send_test_message()
        
        if not test_success:
            print("⚠️  テストメッセージ送信に失敗しましたが、続行します")
        
        # メインループを開始
        print(f"🔄 通知モード: {config.notification_mode}")
        print("📱 Ctrl+C で停止できます")
        
        notification_manager.start()
        
    except KeyboardInterrupt:
        print("\n⏹️  ユーザーによって停止されました")
    except Exception as e:
        print(f"❌ エラーが発生しました: {str(e)}")
        return False
    finally:
        # クリーンアップ
        if 'notification_manager' in locals():
            notification_manager.stop()
        print("👋 アプリケーションを終了します")
    
    return True

def show_status():
    """現在の状態を表示"""
    try:
        config = Config()
        config.validate()
        
        slack_client = SlackClient(config.slack_bot_token)
        line_client = LineClient(config.line_channel_access_token)
        notification_manager = NotificationManager(config, slack_client, line_client)
        
        status = notification_manager.get_status()
        
        print("📊 現在の状態:")
        print(f"  モード: {status['mode']}")
        print(f"  実行中: {'はい' if status['running'] else 'いいえ'}")
        print(f"  最終チェック時刻: {status['last_check_time'] or '未設定'}")
        print(f"  キャッシュメッセージ数: {status['cached_messages']}")
        print(f"  送信済みメッセージ数: {status['sent_messages_count']}")
        
    except Exception as e:
        print(f"❌ 状態取得エラー: {str(e)}")

def send_test():
    """テストメッセージを送信"""
    try:
        config = Config()
        config.validate()
        
        slack_client = SlackClient(config.slack_bot_token)
        line_client = LineClient(config.line_channel_access_token)
        notification_manager = NotificationManager(config, slack_client, line_client)
        
        success = notification_manager.send_test_message()
        
        if success:
            print("✅ テストメッセージ送信成功")
        else:
            print("❌ テストメッセージ送信失敗")
            
    except Exception as e:
        print(f"❌ テスト送信エラー: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "status":
            show_status()
        elif command == "test":
            send_test()
        elif command == "help":
            print("使用法:")
            print("  python main.py          - アプリケーションを開始")
            print("  python main.py status   - 現在の状態を表示")
            print("  python main.py test     - テストメッセージを送信")
            print("  python main.py help     - このヘルプを表示")
        else:
            print(f"❌ 不明なコマンド: {command}")
            print("python main.py help でヘルプを表示")
    else:
        main()
