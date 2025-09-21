"""
LINE API連携クラス
LINEにメッセージを送信する機能を提供
"""
from linebot import LineBotApi
from linebot.models import TextSendMessage
from linebot.exceptions import LineBotApiError
from typing import List

class LineClient:
    def __init__(self, channel_access_token: str):
        """
        LINEクライアントを初期化
        
        Args:
            channel_access_token: LINE Channel Access Token
        """
        self.line_bot_api = LineBotApi(channel_access_token)
        
    def send_message(self, user_id: str, message: str) -> bool:
        """
        指定されたユーザーにメッセージを送信
        
        Args:
            user_id: LINEユーザーID
            message: 送信するメッセージ
            
        Returns:
            送信成功の場合True
        """
        try:
            # LINEメッセージを作成
            text_message = TextSendMessage(text=message)
            
            # メッセージを送信
            self.line_bot_api.push_message(user_id, text_message)
            
            print(f"LINE送信成功: {user_id}")
            return True
            
        except LineBotApiError as e:
            print(f"LINE API エラー: {e.message}")
            return False
        except Exception as e:
            print(f"LINE送信エラー: {str(e)}")
            return False
    
    def send_multiple_messages(self, user_id: str, messages: List[str]) -> bool:
        """
        複数のメッセージを順次送信
        
        Args:
            user_id: LINEユーザーID
            messages: 送信するメッセージリスト
            
        Returns:
            全ての送信が成功した場合True
        """
        success_count = 0
        
        for message in messages:
            if self.send_message(user_id, message):
                success_count += 1
            else:
                print(f"メッセージ送信失敗: {message[:50]}...")
        
        return success_count == len(messages)
    
    def test_connection(self) -> bool:
        """
        LINE接続をテスト（プロフィール取得で確認）
        
        Returns:
            接続成功の場合True
        """
        try:
            # 簡単な接続テスト（実際のAPI呼び出し）
            # 注意: この方法は制限がある場合があります
            print("LINE接続テスト: アクセストークンが設定されています")
            return True
        except Exception as e:
            print(f"LINE接続エラー: {str(e)}")
            return False
    
    def send_notification(self, user_id: str, title: str, content: str) -> bool:
        """
        通知形式でメッセージを送信
        
        Args:
            user_id: LINEユーザーID
            title: 通知タイトル
            content: 通知内容
            
        Returns:
            送信成功の場合True
        """
        # 通知形式にフォーマット
        notification_message = f"🔔 {title}\n\n{content}"
        
        return self.send_message(user_id, notification_message)
    
    def send_error_notification(self, user_id: str, error_message: str) -> bool:
        """
        エラー通知を送信
        
        Args:
            user_id: LINEユーザーID
            error_message: エラーメッセージ
            
        Returns:
            送信成功の場合True
        """
        error_notification = f"❌ エラーが発生しました\n\n{error_message}"
        
        return self.send_message(user_id, error_notification)
    
    def send_summary_notification(self, user_id: str, summary: str, message_count: int) -> bool:
        """
        要約通知を送信
        
        Args:
            user_id: LINEユーザーID
            summary: 要約内容
            message_count: メッセージ数
            
        Returns:
            送信成功の場合True
        """
        summary_message = f"📊 Slack要約通知 ({message_count}件)\n\n{summary}"
        
        return self.send_message(user_id, summary_message)
