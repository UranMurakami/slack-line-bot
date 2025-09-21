"""
AI要約クラス
OpenAI APIを使用してメッセージを要約
"""
import openai
from typing import List, Dict
import json

class AISummarizer:
    def __init__(self, api_key: str, model: str = "gpt-3.5-turbo", slack_client=None):
        """
        AI要約クラスを初期化
        
        Args:
            api_key: OpenAI APIキー
            model: 使用するモデル名
            slack_client: Slackクライアントのインスタンス（オプション）
        """
        self.client = openai.OpenAI(api_key=api_key)
        self.model = model
        self.slack_client = slack_client
    
    def summarize_messages(self, messages: List[Dict]) -> str:
        """
        メッセージリストをAI要約
        
        Args:
            messages: Slackメッセージのリスト
            
        Returns:
            要約されたテキスト
        """
        if not messages:
            return "メッセージがありません。"
        
        # メッセージをテキスト形式に変換
        message_texts = []
        for message in messages:
            user = self._clean_user_id(message.get('user', '不明'))
            text = self._clean_message_text(message.get('text', ''))
            timestamp = message.get('timestamp', '')
            
            if text and text != "(メッセージなし)":
                message_texts.append(f"[{timestamp}] {user}: {text}")
        
        if not message_texts:
            return "要約可能なメッセージがありません。"
        
        # メッセージを結合
        combined_messages = "\n".join(message_texts)
        
        # AI要約のプロンプトを作成
        prompt = self._create_summary_prompt(combined_messages)
        
        try:
            # OpenAI APIを呼び出し
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "あなたはSlackメッセージの要約専門アシスタントです。日本語で簡潔で分かりやすい要約を作成してください。"
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=500,  # 要約は短めに
                temperature=0.3  # 一貫性を保つため低めに設定
            )
            
            summary = response.choices[0].message.content.strip()
            return summary
            
        except Exception as e:
            print(f"AI要約エラー: {str(e)}")
            # エラー時は簡易要約を返す
            return self._fallback_summary(messages)

    def summarize_individual_message(self, message: Dict) -> str:
        """
        個別メッセージをAI要約
        
        Args:
            message: 単一のSlackメッセージ
            
        Returns:
            要約されたテキスト
        """
        if not message:
            return "メッセージがありません。"
        
        user = self._clean_user_id(message.get('user', '不明'))
        text = self._clean_message_text(message.get('text', ''))
        
        if not text or text == "(メッセージなし)":
            return "要約可能なメッセージがありません。"
        
        # 個別メッセージ用のプロンプトを作成
        prompt = f"""以下のメッセージを簡潔に要約してください。要点を2-3個の箇条書きでまとめてください。

要件:
- 各行は「• 」で始める（箇条書き形式）
- 重要なポイントを簡潔にまとめる
- 絵文字は使用しない

メッセージ:
{text}

要約（箇条書き形式）:"""
        
        try:
            # OpenAI APIを呼び出し
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "あなたは効率的なメッセージ要約アシスタントです。日本語で簡潔に要約してください。"},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=150,
                temperature=0.3
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"AI要約エラー: {str(e)}")
            return "要約生成に失敗しました。"
    
    def _create_summary_prompt(self, messages: str) -> str:
        """
        要約用のプロンプトを作成
        
        Args:
            messages: メッセージテキスト
            
        Returns:
            プロンプト文字列
        """
        prompt = f"""以下のSlackメッセージを要約してください。

要件:
- 重要なポイントを3-5個の箇条書きでまとめる
- 各行は「• 」で始める（箇条書き形式）
- 会話の流れや決定事項があれば含める
- 質問や課題があれば明記する
- 簡潔で分かりやすい日本語で記述する
- 絵文字は使用しない

メッセージ:
{messages}

要約（箇条書き形式）:"""
        
        return prompt
    
    def _fallback_summary(self, messages: List[Dict]) -> str:
        """
        AI要約が失敗した場合の簡易要約
        
        Args:
            messages: メッセージリスト
            
        Returns:
            簡易要約テキスト
        """
        if not messages:
            return "メッセージがありません。"
        
        total_count = len(messages)
        users = set(msg.get('user', '不明') for msg in messages)
        user_count = len(users)
        
        # 最新のタイムスタンプ
        latest_time = messages[0].get('timestamp', '') if messages else ''
        
        # 主要なキーワードを抽出（簡易版）
        all_text = " ".join([
            self._clean_message_text(msg.get('text', '')) 
            for msg in messages 
            if msg.get('text')
        ])
        
        # よく使われる単語を抽出（簡易版）
        words = all_text.split()
        word_freq = {}
        for word in words:
            if len(word) > 2:  # 2文字以上の単語のみ
                word_freq[word] = word_freq.get(word, 0) + 1
        
        # 頻出単語を取得
        frequent_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:5]
        
        summary = f"• メッセージ数: {total_count}件"
        if user_count > 1:
            summary += f"\n• 参加者: {user_count}人"
        summary += f"\n• 最新時刻: {latest_time}"
        
        if frequent_words:
            keywords = [word for word, count in frequent_words]
            summary += f"\n• キーワード: {', '.join(keywords)}"
        
        return summary
    
    def _clean_user_id(self, user_id: str) -> str:
        """ユーザーIDをクリーニング"""
        if not user_id or user_id == '不明':
            return '不明'
        
        if user_id.startswith('U'):
            # Slackクライアントがある場合は実際のユーザー名を取得
            if self.slack_client:
                return self.slack_client.get_user_info(user_id)
            else:
                # Slackクライアントがない場合は簡易的にIDを表示
                return f"ユーザー({user_id[:8]}...)"
        
        return user_id
    
    def _clean_message_text(self, text: str) -> str:
        """メッセージテキストをクリーニング"""
        if not text:
            return ""
        
        import re
        
        # Slackのメンション形式をクリーニング
        text = re.sub(r'<@[UW]\w+>', '@ユーザー', text)
        
        # Slackのチャンネルリンクをクリーニング
        text = re.sub(r'<#C\w+\|[^>]+>', '#チャンネル', text)
        
        # その他のSlackリンク形式をクリーニング
        text = re.sub(r'<[^>]+>', '', text)
        
        # 余分な空白を削除
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def test_connection(self) -> bool:
        """
        OpenAI API接続をテスト
        
        Returns:
            接続成功の場合True
        """
        try:
            # 簡単なテストリクエスト
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "user", "content": "テスト"}
                ],
                max_tokens=10
            )
            
            print("OpenAI API接続成功")
            return True
            
        except Exception as e:
            print(f"OpenAI API接続エラー: {str(e)}")
            return False
