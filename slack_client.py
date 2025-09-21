"""
Slack API連携クラス
Slackからメッセージを取得する機能を提供
"""
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
import time
from typing import List, Dict, Optional

class SlackClient:
    def __init__(self, bot_token: str):
        """
        Slackクライアントを初期化
        
        Args:
            bot_token: Slack Bot Token (xoxb-で始まる)
        """
        self.client = WebClient(token=bot_token)
        
    def get_latest_messages(self, channel_id: str, limit: int = 10) -> List[Dict]:
        """
        指定されたチャンネルから最新のメッセージを取得
        
        Args:
            channel_id: SlackチャンネルID (Cで始まる)
            limit: 取得するメッセージ数
            
        Returns:
            メッセージのリスト（各メッセージは辞書形式）
        """
        try:
            # conversations.history APIを使用してメッセージを取得
            response = self.client.conversations_history(
                channel=channel_id,
                limit=limit
            )
            
            messages = []
            for message in response['messages']:
                # ボットメッセージやシステムメッセージを除外
                if not message.get('bot_id') and not message.get('subtype'):
                    message_data = {
                        'ts': message.get('ts'),  # タイムスタンプ（IDとして使用）
                        'user': message.get('user', '不明'),
                        'text': message.get('text', ''),
                        'timestamp': self._convert_timestamp(message.get('ts')),
                        'channel': channel_id
                    }
                    messages.append(message_data)
            
            return messages
            
        except SlackApiError as e:
            print(f"Slack API エラー: {e.response['error']}")
            return []
        except Exception as e:
            print(f"メッセージ取得エラー: {str(e)}")
            return []
    
    def get_new_messages_since(self, channel_id: str, since_timestamp: str, limit: int = 10) -> List[Dict]:
        """
        指定されたタイムスタンプ以降の新しいメッセージを取得
        
        Args:
            channel_id: SlackチャンネルID
            since_timestamp: このタイムスタンプ以降のメッセージを取得
            limit: 取得するメッセージ数
            
        Returns:
            新しいメッセージのリスト
        """
        try:
            response = self.client.conversations_history(
                channel=channel_id,
                limit=limit,
                oldest=since_timestamp  # このタイムスタンプ以降のメッセージ
            )
            
            messages = []
            for message in response['messages']:
                # ボットメッセージやシステムメッセージを除外
                if not message.get('bot_id') and not message.get('subtype'):
                    message_data = {
                        'ts': message.get('ts'),
                        'user': message.get('user', '不明'),
                        'text': message.get('text', ''),
                        'timestamp': self._convert_timestamp(message.get('ts')),
                        'channel': channel_id
                    }
                    messages.append(message_data)
            
            return messages
            
        except SlackApiError as e:
            print(f"Slack API エラー: {e.response['error']}")
            return []
        except Exception as e:
            print(f"メッセージ取得エラー: {str(e)}")
            return []
    
    def _convert_timestamp(self, ts: str) -> str:
        """
        Slackのタイムスタンプを読みやすい形式に変換
        
        Args:
            ts: Slackタイムスタンプ (例: "1234567890.123456")
            
        Returns:
            フォーマットされた日時文字列
        """
        try:
            # Slackのタイムスタンプは秒単位の浮動小数点数
            timestamp = float(ts)
            return time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(timestamp))
        except (ValueError, TypeError):
            return "不明"
    
    def get_user_info(self, user_id: str) -> str:
        """
        ユーザーIDからユーザー名を取得
        
        Args:
            user_id: SlackユーザーID (Uで始まる)
            
        Returns:
            ユーザー名（取得できない場合はIDを返す）
        """
        try:
            response = self.client.users_info(user=user_id)
            user_info = response['user']
            
            # 表示名を優先、なければ実名、なければユーザー名
            display_name = user_info.get('profile', {}).get('display_name')
            real_name = user_info.get('profile', {}).get('real_name')
            user_name = user_info.get('name')
            
            if display_name and display_name.strip():
                return display_name
            elif real_name and real_name.strip():
                return real_name
            elif user_name:
                return user_name
            else:
                return f"ユーザー({user_id[:8]}...)"
                
        except SlackApiError as e:
            error_code = e.response.get('error', '')
            if error_code == 'missing_scope':
                # スコープ不足の場合は、簡易的なユーザー名を生成
                return self._generate_simple_user_name(user_id)
            else:
                print(f"ユーザー情報取得エラー: {error_code}")
                return f"ユーザー({user_id[:8]}...)"
        except Exception as e:
            print(f"ユーザー情報取得エラー: {str(e)}")
            return f"ユーザー({user_id[:8]}...)"
    
    def _generate_simple_user_name(self, user_id: str) -> str:
        """
        スコープ不足時の簡易ユーザー名生成
        
        Args:
            user_id: SlackユーザーID
            
        Returns:
            簡易的なユーザー名
        """
        # ユーザーIDの最後の部分を使用して簡易的な名前を生成
        if len(user_id) > 8:
            suffix = user_id[-4:]
            return f"ユーザー{suffix}"
        else:
            return f"ユーザー({user_id[:8]}...)"
    
    def test_connection(self) -> bool:
        """
        Slack接続をテスト
        
        Returns:
            接続成功の場合True
        """
        try:
            response = self.client.auth_test()
            print(f"Slack接続成功: {response['user']}として接続")
            return True
        except SlackApiError as e:
            print(f"Slack接続エラー: {e.response['error']}")
            return False
