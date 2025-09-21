#!/usr/bin/env python3
"""
まとめ通知モードのデバッグスクリプト
"""

import sys
import os
import time
from datetime import datetime
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import Config
from notification_manager import NotificationManager
from slack_client import SlackClient
from line_client import LineClient

def debug_batch_mode():
    """まとめ通知モードをデバッグ"""
    print("🔍 まとめ通知モードデバッグ")
    print("=" * 50)
    
    # 設定を読み込み
    config = Config()
    print(f"📋 現在の設定:")
    print(f"  - 通知モード: {config.notification_mode}")
    print(f"  - バッチ間隔: {config.batch_interval}分")
    print(f"  - 最大メッセージ数: {config.max_messages}")
    print(f"  - AI要約: {'有効' if config.use_ai_summary else '無効'}")
    print()
    
    # クライアントを初期化
    slack_client = SlackClient(config.slack_bot_token)
    line_client = LineClient(config.line_channel_access_token)
    
    # 通知管理クラスを初期化
    notification_manager = NotificationManager(config, slack_client, line_client)
    
    print("🧪 まとめ通知モードのテスト開始")
    print(f"⏰ 開始時刻: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"⏱️  次のチェックまで: {config.batch_interval}分")
    print()
    
    # 初回チェック
    print("🔍 初回メッセージチェック...")
    try:
        # 最新のメッセージを取得
        messages = slack_client.get_latest_messages(
            config.slack_channel_id,
            config.max_messages
        )
        
        if messages:
            print(f"✅ {len(messages)}件のメッセージを取得")
            for i, msg in enumerate(messages[:3], 1):
                text_preview = msg.get('text', '')[:50] + "..." if len(msg.get('text', '')) > 50 else msg.get('text', '')
                print(f"  {i}. {msg.get('user', 'N/A')}: {text_preview}")
            
            # キャッシュに追加
            notification_manager.message_cache.extend(messages)
            notification_manager.last_check_time = messages[0]['ts']
            
            print(f"📦 キャッシュに{len(messages)}件のメッセージを追加")
        else:
            print("⚠️ メッセージが見つかりませんでした")
            
    except Exception as e:
        print(f"❌ メッセージ取得エラー: {str(e)}")
        return
    
    print()
    print("⏳ まとめ通知の送信テスト...")
    
    # まとめ通知を送信
    try:
        notification_manager._send_batch_notification()
        print("✅ まとめ通知の送信処理が完了しました")
    except Exception as e:
        print(f"❌ まとめ通知送信エラー: {str(e)}")
    
    print()
    print("🔄 継続監視テスト（30秒間）...")
    print("Slackにメッセージを送信して、通知が来るかテストしてください")
    
    # 30秒間監視
    start_time = time.time()
    check_count = 0
    
    while time.time() - start_time < 30:
        try:
            check_count += 1
            print(f"🔍 チェック {check_count}: {datetime.now().strftime('%H:%M:%S')}")
            
            # 新しいメッセージをチェック
            since_timestamp = notification_manager.last_check_time
            
            if since_timestamp:
                messages = slack_client.get_new_messages_since(
                    config.slack_channel_id,
                    since_timestamp,
                    config.max_messages
                )
                
                if messages:
                    print(f"  📨 {len(messages)}件の新しいメッセージを発見")
                    notification_manager.message_cache.extend(messages)
                    notification_manager.last_check_time = messages[0]['ts']
                    
                    # 即座にまとめ通知を送信（テスト用）
                    print("  📤 テスト用まとめ通知を送信...")
                    notification_manager._send_batch_notification()
                else:
                    print("  📭 新しいメッセージなし")
            else:
                print("  ⚠️ 前回チェック時刻が設定されていません")
            
            time.sleep(5)  # 5秒間隔でチェック
            
        except Exception as e:
            print(f"  ❌ チェックエラー: {str(e)}")
            time.sleep(5)
    
    print()
    print("✅ デバッグテスト完了")
    print(f"📊 チェック回数: {check_count}回")
    print(f"📦 キャッシュ内メッセージ数: {len(notification_manager.message_cache)}件")

if __name__ == "__main__":
    debug_batch_mode()
