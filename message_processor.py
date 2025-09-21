"""
メッセージ処理・要約クラス
Slackメッセージを整形・要約してLINE送信用のフォーマットに変換
"""
from typing import List, Dict, Optional
import re
from datetime import datetime

class MessageProcessor:
    def __init__(self, ai_summarizer=None, slack_client=None):
        """
        メッセージプロセッサを初期化
        
        Args:
            ai_summarizer: AI要約クラスのインスタンス（オプション）
            slack_client: Slackクライアントのインスタンス（オプション）
        """
        self.sent_messages = set()  # 送信済みメッセージのIDを保存（重複防止）
        self.ai_summarizer = ai_summarizer
        self.slack_client = slack_client
        
    def process_messages(self, messages: List[Dict]) -> str:
        """
        メッセージリストを処理してLINE送信用のテキストに変換
        
        Args:
            messages: Slackメッセージのリスト
            
        Returns:
            LINE送信用のフォーマットされたテキスト
        """
        if not messages:
            return "新しいメッセージはありません。"
        
        # 重複メッセージを除外
        new_messages = []
        for message in messages:
            message_id = message.get('ts')
            if message_id and message_id not in self.sent_messages:
                new_messages.append(message)
                self.sent_messages.add(message_id)
        
        if not new_messages:
            return "新しいメッセージはありません。"
        
        # AI要約を使用する場合
        if self.ai_summarizer and len(new_messages) > 1:
            return self._format_with_ai_summary(new_messages)
        else:
            # 従来の整形処理
            return self._format_messages(new_messages)
    
    def _format_messages(self, messages: List[Dict]) -> str:
        """
        メッセージリストをLINE送信用にフォーマット
        
        Args:
            messages: 処理するメッセージリスト
            
        Returns:
            フォーマットされたテキスト
        """
        if len(messages) == 1:
            # 単一メッセージの場合
            message = messages[0]
            return self._format_single_message(message)
        else:
            # 複数メッセージの場合（まとめ通知）
            return self._format_batch_messages(messages)
    
    def _format_single_message(self, message: Dict) -> str:
        """
        単一メッセージをフォーマット
        
        Args:
            message: メッセージ辞書
            
        Returns:
            フォーマットされたテキスト
        """
        user = self._clean_user_id(message.get('user', '不明'))
        text = self._clean_message_text(message.get('text', ''))
        timestamp = message.get('timestamp', '')
        
        return f"📢 Slack通知\n\n👤 {user}\n⏰ {timestamp}\n\n💬 {text}"
    
    def _format_batch_messages(self, messages: List[Dict]) -> str:
        """
        複数メッセージをまとめてフォーマット
        
        Args:
            messages: メッセージリスト
            
        Returns:
            フォーマットされたテキスト
        """
        # 最新のタイムスタンプを取得
        latest_time = messages[0].get('timestamp', '')
        
        # ヘッダー
        header = f"📢 Slack通知まとめ ({len(messages)}件)\n⏰ {latest_time}\n"
        header += "=" * 30 + "\n\n"
        
        # メッセージ一覧
        message_list = []
        for i, message in enumerate(messages, 1):
            user = self._clean_user_id(message.get('user', '不明'))
            text = self._clean_message_text(message.get('text', ''))
            timestamp = message.get('timestamp', '')
            
            # メッセージが長い場合は切り詰め
            if len(text) > 100:
                text = text[:97] + "..."
            
            message_item = f"{i}. 👤 {user} ({timestamp})\n   💬 {text}\n"
            message_list.append(message_item)
        
        return header + "\n".join(message_list)
    
    def _format_with_ai_summary(self, messages: List[Dict]) -> str:
        """
        AI要約を使用してメッセージをフォーマット
        
        Args:
            messages: メッセージリスト
            
        Returns:
            AI要約を含むフォーマットされたテキスト
        """
        # 時間範囲を取得
        if messages:
            start_ts = messages[-1].get('ts', '')
            end_ts = messages[0].get('ts', '')
            if start_ts and end_ts:
                try:
                    start_time_obj = datetime.fromtimestamp(float(start_ts))
                    end_time_obj = datetime.fromtimestamp(float(end_ts))
                    time_range = f"{start_time_obj.strftime('%Y-%m-%d %H:%M:%S')}～{end_time_obj.strftime('%Y-%m-%d %H:%M:%S')}"
                except:
                    time_range = "時間範囲不明"
            else:
                time_range = "時間範囲不明"
        else:
            time_range = ""
        
        # AI要約を生成
        try:
            ai_summary = self.ai_summarizer.summarize_messages(messages)
            
            # ヘッダー
            header = f"📢 Slack通知\n⏰ {time_range}\n"
            header += "=" * 30 + "\n\n"
            
            # 要約対象メッセージを表示（新しい形式）
            target_section = "🤖 要約対象メッセージ:\n\n"
            for message in messages:
                user = self._clean_user_id(message.get('user', '不明'))
                timestamp = message.get('ts', '')  # Slackメッセージのtsフィールドを使用
                # 時刻を時:分形式に変換
                if timestamp:
                    try:
                        time_obj = datetime.fromtimestamp(float(timestamp))
                        time_str = time_obj.strftime('%H:%M')
                    except:
                        time_str = '--:--'
                else:
                    time_str = '--:--'
                # 原文は表示せず、時刻とユーザー名のみ
                target_section += f"{time_str} {user}（長文メッセージ）\n"
            target_section += "\n"
            
            # メッセージ一覧（新しい形式）
            details_section = "📋 メッセージ一覧:\n\n"
            for message in messages[:5]:  # 最大5件まで表示
                user = self._clean_user_id(message.get('user', '不明'))
                text = self._clean_message_text(message.get('text', ''))
                
                # 長文メッセージにはAI要約を適用
                if len(text) >= 80:
                    individual_summary = self.ai_summarizer.summarize_individual_message(message)
                    details_section += f"{user}: {individual_summary}\n"
                else:
                    # 短文メッセージは原文のまま表示
                    details_section += f"{user}: {text}\n"
            
            if len(messages) > 5:
                details_section += f"...他 {len(messages) - 5}件のメッセージ\n"
            
            return header + target_section + details_section
            
        except Exception as e:
            print(f"AI要約エラー: {str(e)}")
            # エラー時は従来のフォーマットを使用
            return self._format_messages(messages)
    
    def _clean_user_id(self, user_id: str) -> str:
        """
        ユーザーIDをクリーニング（SlackのユーザーIDを読みやすく）
        
        Args:
            user_id: SlackユーザーID
            
        Returns:
            クリーニングされたユーザー表示名
        """
        if not user_id or user_id == '不明':
            return '不明'
        
        # SlackのユーザーID形式をチェック
        if user_id.startswith('U'):
            # Slackクライアントがある場合は実際のユーザー名を取得
            if self.slack_client:
                return self.slack_client.get_user_info(user_id)
            else:
                # Slackクライアントがない場合は簡易的にIDを表示
                return f"ユーザー({user_id[:8]}...)"
        
        return user_id
    
    def _clean_message_text(self, text: str) -> str:
        """
        メッセージテキストをクリーニング
        
        Args:
            text: 元のメッセージテキスト
            
        Returns:
            クリーニングされたテキスト
        """
        if not text:
            return "(メッセージなし)"
        
        # Slackのメンション形式をクリーニング
        text = re.sub(r'<@[UW]\w+>', '@ユーザー', text)
        
        # Slackのチャンネルリンクをクリーニング
        text = re.sub(r'<#C\w+\|[^>]+>', '#チャンネル', text)
        
        # その他のSlackリンク形式をクリーニング
        text = re.sub(r'<[^>]+>', '', text)
        
        # 余分な空白を削除
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def get_message_summary(self, messages: List[Dict]) -> str:
        """
        メッセージの簡易要約を生成（無料版）
        
        Args:
            messages: メッセージリスト
            
        Returns:
            要約テキスト
        """
        if not messages:
            return "メッセージなし"
        
        # 基本的な統計情報
        total_count = len(messages)
        users = set(msg.get('user', '不明') for msg in messages)
        user_count = len(users)
        
        # 最新のタイムスタンプ
        latest_time = messages[0].get('timestamp', '') if messages else ''
        
        summary = f"📊 要約: {total_count}件のメッセージ"
        if user_count > 1:
            summary += f" ({user_count}人のユーザー)"
        summary += f"\n⏰ 最新: {latest_time}"
        
        return summary
    
    def clear_sent_messages(self):
        """送信済みメッセージリストをクリア（テスト用）"""
        self.sent_messages.clear()
