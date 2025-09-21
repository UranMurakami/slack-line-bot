#!/usr/bin/env python3
"""
LINEメッセージ送信テスト（送り主名表示確認用）
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import Config
from line_client import LineClient

def test_line_message():
    """LINEメッセージ送信をテスト"""
    print("🧪 LINEメッセージ送信テスト")
    print("=" * 50)
    
    # 設定を読み込み
    config = Config()
    
    # LINEクライアントを初期化
    line_client = LineClient(config.line_channel_access_token)
    
    # テスト用のメッセージを作成
    test_message = """📢 Slack通知まとめ
⏰ 2025-09-15 18:49:31～18:54:31
==============================

🤖 AI要約（1件の長いメッセージ）:
- 明日の定例会議は10時から第2会議室で行う
- 事前に資料が配布されているので確認し、質問や意見を準備すること
- 会議資料の準備も各自でお願いする

📋 要約対象メッセージ:
👤 村上羽蘭: 【業務連絡】明日の定例会議は10時より第2会議室にて実施します。資料は事前に配布済みですので、各自必ず内容を確認し、質問や意見を整理のうえご参加ください。また、会議資料の準備もお願いします。

📝 短いメッセージ（2件）:
👤 村上羽蘭: お疲れ様です。本日予定していた納品に関して、先方より一部修正の要望が入りました。内容については別途連絡いたしますので、ご確認をお願いします。
👤 村上羽蘭: こんばんは"""
    
    print("📤 テストメッセージを送信中...")
    print("=" * 30)
    print(test_message)
    print("=" * 30)
    
    # LINEに送信
    success = line_client.send_message(
        config.line_user_id,
        test_message
    )
    
    if success:
        print("✅ テストメッセージ送信成功")
        print("📱 LINEでメッセージを確認してください")
    else:
        print("❌ テストメッセージ送信失敗")

if __name__ == "__main__":
    test_line_message()
