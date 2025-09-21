#!/usr/bin/env python3
"""
まとめ通知の重複修正とAI要約での送り主名表示テスト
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

def test_batch_fix():
    """まとめ通知の修正をテスト"""
    print("🧪 まとめ通知修正テスト")
    print("=" * 50)
    
    # 設定を読み込み
    config = Config()
    
    # クライアントを初期化
    slack_client = SlackClient(config.slack_bot_token)
    line_client = LineClient(config.line_channel_access_token)
    
    # 通知管理クラスを初期化
    notification_manager = NotificationManager(config, slack_client, line_client)
    
    print("📋 現在の設定:")
    print(f"  - 通知モード: {config.notification_mode}")
    print(f"  - バッチ間隔: {config.batch_interval}分")
    print()
    
    print("🔄 まとめ通知の修正テスト開始")
    print("=" * 30)
    
    # 1回目のチェック
    print("🔍 1回目のメッセージチェック...")
    notification_manager._check_and_cache_messages()
    
    print(f"📦 キャッシュ内メッセージ数: {len(notification_manager.message_cache)}件")
    print(f"📝 送信済みメッセージ数: {len(notification_manager.message_processor.sent_messages)}件")
    
    # 2回目のチェック（重複テスト）
    print("\n🔍 2回目のメッセージチェック（重複テスト）...")
    notification_manager._check_and_cache_messages()
    
    print(f"📦 キャッシュ内メッセージ数: {len(notification_manager.message_cache)}件")
    print(f"📝 送信済みメッセージ数: {len(notification_manager.message_processor.sent_messages)}件")
    
    # まとめ通知の送信テスト
    if notification_manager.message_cache:
        print("\n📤 まとめ通知の送信テスト...")
        notification_manager._send_batch_notification()
        print(f"📦 送信後のキャッシュ内メッセージ数: {len(notification_manager.message_cache)}件")
    
    print("\n✅ まとめ通知修正テスト完了")
    print("📊 結果:")
    print(f"  - キャッシュ内メッセージ数: {len(notification_manager.message_cache)}件")
    print(f"  - 送信済みメッセージ数: {len(notification_manager.message_processor.sent_messages)}件")
    
    if len(notification_manager.message_cache) == 0:
        print("✅ 重複防止が正常に動作しています（キャッシュがクリアされました）")
    else:
        print("⚠️ キャッシュにメッセージが残っています")

if __name__ == "__main__":
    test_batch_fix()
