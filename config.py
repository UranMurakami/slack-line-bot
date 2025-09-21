"""
設定管理クラス
環境変数から設定を読み込み、アプリケーション全体で使用する
"""
import os
from dotenv import load_dotenv

class Config:
    def __init__(self):
        # config.envファイルを読み込み
        load_dotenv('config.env')
        
        # Slack設定
        self.slack_bot_token = os.getenv('SLACK_BOT_TOKEN')
        self.slack_channel_id = os.getenv('SLACK_CHANNEL_ID')
        
        # LINE設定
        self.line_channel_access_token = os.getenv('LINE_CHANNEL_ACCESS_TOKEN')
        self.line_user_id = os.getenv('LINE_USER_ID')
        
        # 通知設定
        self.notification_mode = os.getenv('NOTIFICATION_MODE', 'batch')  # デフォルトはまとめ通知
        self.batch_interval = int(os.getenv('BATCH_INTERVAL', 5))  # デフォルト5分
        self.max_messages = int(os.getenv('MAX_MESSAGES', 10))  # デフォルト10件
        self.instant_check_interval = int(os.getenv('INSTANT_CHECK_INTERVAL', 5))  # デフォルト5秒
        
        # AI要約設定
        self.use_ai_summary = os.getenv('USE_AI_SUMMARY', 'false').lower() == 'true'
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        self.ai_model = os.getenv('AI_MODEL', 'gpt-3.5-turbo')
        
    def validate(self):
        """設定の妥当性をチェック"""
        required_vars = [
            'slack_bot_token',
            'slack_channel_id', 
            'line_channel_access_token',
            'line_user_id'
        ]
        
        missing_vars = []
        for var in required_vars:
            if not getattr(self, var):
                missing_vars.append(var.upper())
        
        if missing_vars:
            raise ValueError(f"以下の環境変数が設定されていません: {', '.join(missing_vars)}")
        
        if self.notification_mode not in ['instant', 'batch']:
            raise ValueError("NOTIFICATION_MODEは'instant'または'batch'である必要があります")
        
        # AI要約設定のチェック
        if self.use_ai_summary and not self.openai_api_key:
            raise ValueError("AI要約を使用する場合はOPENAI_API_KEYが必要です")
        
        return True
