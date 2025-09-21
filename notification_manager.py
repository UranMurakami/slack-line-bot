"""
通知管理クラス
即通知モード・まとめ通知モードの管理とスケジューリング
"""
import time
import threading
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import json
import os

from slack_client import SlackClient
from line_client import LineClient
from message_processor import MessageProcessor
from ai_summarizer import AISummarizer

class NotificationManager:
    def __init__(self, config, slack_client: SlackClient, line_client: LineClient):
        """
        通知管理クラスを初期化
        
        Args:
            config: 設定オブジェクト
            slack_client: Slackクライアント
            line_client: LINEクライアント
        """
        self.config = config
        self.slack_client = slack_client
        self.line_client = line_client
        
        # AI要約機能の初期化（必ず初期化を保証）
        self.ai_summarizer = None
        if config.use_ai_summary and config.openai_api_key:
            try:
                self.ai_summarizer = AISummarizer(config.openai_api_key, config.ai_model, slack_client)
                print(f"✅ AI要約機能を有効化: {config.ai_model}")
            except Exception as e:
                print(f"⚠️  AI要約機能の初期化に失敗: {str(e)}")
                print("従来の要約機能を使用します")
                # エラー時でもNoneを明示的に設定
                self.ai_summarizer = None
        else:
            print("⚠️  AI要約機能が無効です（設定を確認してください）")
            self.ai_summarizer = None
        
        # MessageProcessorには必ずai_summarizerとslack_clientを渡す（Noneでも可）
        self.message_processor = MessageProcessor(self.ai_summarizer, self.slack_client)
        
        # まとめ通知モード用のキャッシュ
        self.message_cache = []
        self.last_check_time = None
        
        # 状態ファイル（重複防止用）
        self.state_file = "notification_state.json"
        self._load_state()
        
        # スレッド制御
        self.running = False
        self.thread = None
    
    def start(self):
        """通知管理を開始"""
        if self.config.notification_mode == 'instant':
            print("即通知モードで開始")
            self._start_instant_mode()
        else:
            print(f"まとめ通知モードで開始（間隔: {self.config.batch_interval}分）")
            self._start_batch_mode()
    
    def stop(self):
        """通知管理を停止"""
        self.running = False
        if self.thread:
            self.thread.join()
        self._save_state()
    
    def _start_instant_mode(self):
        """即通知モードを開始"""
        self.running = True
        print("即通知モード: Slackメッセージを監視中...")
        
        while self.running:
            try:
                self._check_and_send_instant()
                time.sleep(self.config.instant_check_interval)  # 設定可能な間隔でチェック
            except KeyboardInterrupt:
                print("即通知モードを停止中...")
                break
            except Exception as e:
                print(f"即通知モードエラー: {str(e)}")
                time.sleep(60)  # エラー時は1分待機
    
    def _start_batch_mode(self):
        """まとめ通知モードを開始"""
        self.running = True
        self.thread = threading.Thread(target=self._batch_worker)
        self.thread.daemon = True
        self.thread.start()
        
        # メインスレッドを待機（まとめ通知モードでも継続実行）
        try:
            while self.running:
                time.sleep(1)  # 1秒間隔でチェック
        except KeyboardInterrupt:
            print("まとめ通知モードを停止中...")
            self.running = False
    
    def _batch_worker(self):
        """まとめ通知モードのワーカースレッド"""
        while self.running:
            try:
                # 新しいメッセージをチェックしてキャッシュに保存
                self._check_and_cache_messages()
                
                # キャッシュにメッセージがある場合はまとめ通知を送信
                if self.message_cache:
                    print(f"📤 まとめ通知を送信します（{len(self.message_cache)}件のメッセージ）")
                    self._send_batch_notification()
                else:
                    print("📭 送信するメッセージがありません")
                
                # 5分間隔で次のチェックを実行
                print(f"⏰ {self.config.batch_interval}分間隔でまとめ通知を送信します...")
                time.sleep(self.config.batch_interval * 60)  # 指定分待機
                    
            except KeyboardInterrupt:
                print("まとめ通知モードを停止中...")
                break
            except Exception as e:
                print(f"まとめ通知モードエラー: {str(e)}")
                time.sleep(60)  # エラー時は1分待機
    
    def _check_and_send_instant(self):
        """即通知: 新しいメッセージをチェックして即座に送信"""
        # 前回チェック以降の新しいメッセージを取得
        since_timestamp = self.last_check_time
        
        if since_timestamp:
            messages = self.slack_client.get_new_messages_since(
                self.config.slack_channel_id,
                since_timestamp,
                self.config.max_messages
            )
        else:
            # 初回実行時は最新のメッセージを取得
            messages = self.slack_client.get_latest_messages(
                self.config.slack_channel_id,
                self.config.max_messages
            )
        
        if messages:
            # 重複メッセージを除外（MessageProcessorの重複チェック機能を使用）
            new_messages = []
            for message in messages:
                message_id = message.get('ts')
                if message_id and message_id not in self.message_processor.sent_messages:
                    new_messages.append(message)
            
            if not new_messages:
                print("📭 新しいメッセージはありません（全て送信済み）")
                return
            
            # 最新のメッセージのタイムスタンプを更新
            self.last_check_time = new_messages[0]['ts']
            
            # デバッグログ: メッセージ件数と内容の冒頭を表示
            print(f"🔍 即通知: {len(new_messages)}件の新しいメッセージを取得")
            for i, msg in enumerate(new_messages[:3], 1):  # 最大3件まで表示
                text_preview = msg.get('text', '')[:50] + "..." if len(msg.get('text', '')) > 50 else msg.get('text', '')
                print(f"  {i}. {msg.get('user', 'N/A')}: {text_preview}")
            
            # 80文字以上のメッセージがあるかチェック
            long_messages = [msg for msg in new_messages if len(self._clean_message_text(msg.get('text', ''))) >= 80]
            
            # AI要約が有効で、80文字以上のメッセージがある場合のみAI要約を適用
            if self.ai_summarizer and long_messages:
                print(f"🤖 AI要約を適用: {len(long_messages)}件の長いメッセージ（80文字以上）")
                try:
                    # 80文字以上のメッセージのみAI要約を実行
                    ai_summary = self.ai_summarizer.summarize_messages(long_messages)
                    
                    # 時間範囲を計算（最新と最古のメッセージから）
                    if len(messages) > 1:
                        latest_ts = float(messages[0].get('ts', 0))
                        oldest_ts = float(messages[-1].get('ts', 0))
                        latest_time = datetime.fromtimestamp(latest_ts).strftime('%Y-%m-%d %H:%M:%S')
                        oldest_time = datetime.fromtimestamp(oldest_ts).strftime('%Y-%m-%d %H:%M:%S')
                        time_range = f"{oldest_time}～{latest_time}"
                    else:
                        latest_ts = float(messages[0].get('ts', 0))
                        latest_time = datetime.fromtimestamp(latest_ts).strftime('%Y-%m-%d %H:%M:%S')
                        time_range = latest_time
                    
                    # AI要約結果をフォーマット
                    formatted_message = f"📢 Slack通知\n⏰ {time_range}\n"
                    formatted_message += "=" * 30 + "\n\n"
                    
                    # 要約対象メッセージを表示（新しい形式）
                    formatted_message += "🤖 要約対象メッセージ:\n\n"
                    for message in long_messages:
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
                        formatted_message += f"{time_str} {user}（長文メッセージ）\n"
                    formatted_message += "\n"
                    
                    # メッセージ一覧（新しい形式）
                    formatted_message += "📋 メッセージ一覧:\n\n"
                    for i, message in enumerate(new_messages[:5], 1):
                        user = self._clean_user_id(message.get('user', '不明'))
                        text = self._clean_message_text(message.get('text', ''))
                        if len(text) >= 80:
                            # 長文メッセージにはAI要約を適用
                            individual_summary = self.ai_summarizer.summarize_individual_message(message)
                            formatted_message += f"{i}. {user}: {individual_summary}\n"
                        else:
                            # 短文メッセージは原文のまま表示
                            formatted_message += f"{i}. {user}: {text}\n"
                    
                    if len(new_messages) > 5:
                        formatted_message += f"...他 {len(new_messages) - 5}件のメッセージ\n"
                    
                    # LINEに送信
                    success = self.line_client.send_message(
                        self.config.line_user_id,
                        formatted_message
                    )
                    
                    if success:
                        print(f"✅ AI要約通知送信成功: {len(new_messages)}件")
                        # 送信済みメッセージIDを記録
                        for message in new_messages:
                            self.message_processor.sent_messages.add(message['ts'])
                    else:
                        print("❌ AI要約通知送信失敗")
                        
                except Exception as e:
                    print(f"⚠️ AI要約エラー: {str(e)}")
                    print("従来の要約にフォールバック")
                    # エラー時は従来の処理にフォールバック
                    self._send_individual_messages(new_messages)
            else:
                # AI要約が無効、または80文字以上のメッセージがない場合は従来の処理
                if not long_messages:
                    print(f"📝 80文字以上のメッセージなし（{len(new_messages)}件すべて80文字未満）")
                else:
                    print("📝 AI要約が無効のため従来の要約を使用")
                self._send_individual_messages(new_messages)
        
        # 状態を保存
        self._save_state()
    
    def _send_individual_messages(self, messages):
        """個別メッセージを送信（従来の処理）"""
        # メッセージを時系列順で並び替えて番号を付ける
        sorted_messages = sorted(messages, key=lambda x: float(x.get('ts', '0')))
        for i, message in enumerate(sorted_messages, 1):
            user = self._clean_user_id(message.get('user', '不明'))
            text = self._clean_message_text(message.get('text', ''))
            timestamp = message.get('ts', '')
            
            # 時刻を時:分形式に変換
            if timestamp:
                try:
                    time_obj = datetime.fromtimestamp(float(timestamp))
                    time_str = time_obj.strftime('%H:%M')
                except:
                    time_str = '--:--'
            else:
                time_str = '--:--'
            
            formatted_message = f"📢 Slack通知\n\n{i}. 👤 {user}\n⏰ {time_str}\n\n💬 {text}"
            
            success = self.line_client.send_message(
                self.config.line_user_id,
                formatted_message
            )
            
            if success:
                # 送信済みメッセージIDを記録
                self.message_processor.sent_messages.add(message['ts'])
            else:
                print(f"即通知送信失敗: {message['ts']}")
    
    def _clean_user_id(self, user_id: str) -> str:
        """ユーザーIDから実際のユーザー名を取得"""
        if not user_id or user_id == '不明':
            return '不明'
        if user_id.startswith('U'):
            # Slack APIから実際のユーザー名を取得
            return self.slack_client.get_user_info(user_id)
        return user_id
    
    def _clean_message_text(self, text: str) -> str:
        """メッセージテキストをクリーニング"""
        if not text:
            return "(メッセージなし)"
        import re
        text = re.sub(r'<@[UW]\w+>', '@ユーザー', text)
        text = re.sub(r'<#C\w+\|[^>]+>', '#チャンネル', text)
        text = re.sub(r'<[^>]+>', '', text)
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def _check_and_cache_messages(self):
        """まとめ通知: 新しいメッセージをチェックしてキャッシュに保存"""
        # 前回チェック以降の新しいメッセージを取得
        since_timestamp = self.last_check_time
        
        if since_timestamp:
            messages = self.slack_client.get_new_messages_since(
                self.config.slack_channel_id,
                since_timestamp,
                self.config.max_messages
            )
        else:
            # 初回実行時は最新のメッセージを取得
            messages = self.slack_client.get_latest_messages(
                self.config.slack_channel_id,
                self.config.max_messages
            )
        
        if messages:
            # 重複メッセージを除外
            new_messages = []
            for message in messages:
                message_id = message.get('ts')
                if message_id and message_id not in self.message_processor.sent_messages:
                    new_messages.append(message)
            
            if new_messages:
                # 最新のメッセージのタイムスタンプを更新
                self.last_check_time = new_messages[0]['ts']
                
                # キャッシュに追加
                self.message_cache.extend(new_messages)
                
                print(f"キャッシュに{len(new_messages)}件の新しいメッセージを追加")
            else:
                print("新しいメッセージはありません（すべて送信済み）")
        else:
            print("新しいメッセージはありません")
        
        # 状態を保存
        self._save_state()
    
    def _send_batch_notification(self):
        """まとめ通知を送信"""
        if not self.message_cache:
            return
        
        # デバッグログ: キャッシュされたメッセージ件数と内容の冒頭を表示
        print(f"🔍 まとめ通知: {len(self.message_cache)}件のメッセージをキャッシュから処理")
        for i, msg in enumerate(self.message_cache[:3], 1):  # 最大3件まで表示
            text_preview = msg.get('text', '')[:50] + "..." if len(msg.get('text', '')) > 50 else msg.get('text', '')
            print(f"  {i}. {msg.get('user', 'N/A')}: {text_preview}")
        
        # 80文字以上のメッセージと80文字未満のメッセージを分離
        long_messages = [msg for msg in self.message_cache if len(self._clean_message_text(msg.get('text', ''))) >= 80]
        short_messages = [msg for msg in self.message_cache if len(self._clean_message_text(msg.get('text', ''))) < 80]
        
        # 時間範囲を取得（5分間隔の形式）
        if self.message_cache:
            # 最新のメッセージの時刻を基準にする
            latest_ts = self.message_cache[0].get('ts', '')
            if latest_ts:
                try:
                    # 最新メッセージの時刻を取得
                    latest_time_obj = datetime.fromtimestamp(float(latest_ts))
                    
                    # 5分前の時刻を計算
                    start_time_obj = latest_time_obj - timedelta(minutes=5)
                    
                    # 時間範囲を5分間隔で表示
                    time_range = f"{start_time_obj.strftime('%Y-%m-%d %H:%M:%S')}～{latest_time_obj.strftime('%Y-%m-%d %H:%M:%S')}"
                except:
                    time_range = "時間範囲不明"
            else:
                time_range = "時間範囲不明"
        else:
            time_range = ""
        
        # AI要約が有効で、80文字以上のメッセージがある場合
        if self.ai_summarizer and long_messages:
            print(f"🤖 まとめ通知でAI要約を適用: {len(long_messages)}件の長いメッセージ（80文字以上）")
            try:
                # 80文字以上のメッセージのみAI要約を実行
                ai_summary = self.ai_summarizer.summarize_messages(long_messages)
                
                # フォーマットされたメッセージを作成
                formatted_message = f"📢 Slack通知まとめ\n⏰ {time_range}\n"
                formatted_message += "=" * 30 + "\n\n"
                
                # AI要約対象のメッセージの送り主を表示（新しい形式）
                formatted_message += "🤖 要約対象メッセージ:\n\n"
                for message in long_messages:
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
                    formatted_message += f"{time_str} {user}（長文メッセージ）\n"
                formatted_message += "\n"
                
                # メッセージ一覧（短文と長文の両方を表示）
                formatted_message += f"📋 メッセージ一覧:\n\n"
                
                # 全てのメッセージを時系列順で表示（番号付き）
                all_messages = sorted(self.message_cache, key=lambda x: float(x.get('ts', '0')))
                for i, message in enumerate(all_messages, 1):
                    user = self._clean_user_id(message.get('user', '不明'))
                    text = self._clean_message_text(message.get('text', ''))
                    
                    if len(text) >= 80:
                        # 長文メッセージにはAI要約を適用
                        individual_summary = self.ai_summarizer.summarize_individual_message(message)
                        formatted_message += f"{i}. {user}: {individual_summary}\n"
                    else:
                        # 短文メッセージは原文のまま表示
                        formatted_message += f"{i}. {user}: {text}\n"
                formatted_message += "\n"
                
                # LINEに送信
                success = self.line_client.send_message(
                    self.config.line_user_id,
                    formatted_message
                )
                
                if success:
                    print(f"✅ AI要約まとめ通知送信成功: {len(self.message_cache)}件（長い: {len(long_messages)}件、短い: {len(short_messages)}件）")
                    # 送信済みメッセージIDを記録
                    for message in self.message_cache:
                        self.message_processor.sent_messages.add(message['ts'])
                    # キャッシュをクリア
                    self.message_cache.clear()
                else:
                    print("❌ AI要約まとめ通知送信失敗")
                    
            except Exception as e:
                print(f"⚠️ AI要約エラー: {str(e)}")
                print("従来の要約にフォールバック")
                # エラー時は従来の処理にフォールバック
                self._send_batch_with_traditional_summary()
        else:
            # AI要約が無効、または80文字以上のメッセージがない場合は従来の処理
            if not long_messages:
                print(f"📝 80文字以上のメッセージなし（{len(self.message_cache)}件すべて80文字未満）")
            else:
                print("📝 AI要約が無効のため従来の要約を使用")
            self._send_batch_with_traditional_summary()
    
    def _send_batch_with_traditional_summary(self):
        """従来の要約でまとめ通知を送信"""
        if not self.message_cache:
            return
        
        # 時間範囲を取得（5分間隔の形式）
        # 最新のメッセージの時刻を基準にする
        latest_ts = self.message_cache[0].get('ts', '')
        if latest_ts:
            try:
                # 最新メッセージの時刻を取得
                latest_time_obj = datetime.fromtimestamp(float(latest_ts))
                
                # 5分前の時刻を計算
                start_time_obj = latest_time_obj - timedelta(minutes=5)
                
                # 時間範囲を5分間隔で表示
                time_range = f"{start_time_obj.strftime('%Y-%m-%d %H:%M:%S')}～{latest_time_obj.strftime('%Y-%m-%d %H:%M:%S')}"
            except:
                time_range = "時間範囲不明"
        else:
            time_range = "時間範囲不明"
        
        # フォーマットされたメッセージを作成
        formatted_message = f"📢 Slack通知まとめ\n⏰ {time_range}\n"
        formatted_message += "=" * 30 + "\n\n"
        
        # メッセージ一覧を追加（新しい形式）
        formatted_message += "📋 メッセージ一覧:\n\n"
        # メッセージを時系列順で並び替えて番号を付ける
        sorted_messages = sorted(self.message_cache, key=lambda x: float(x.get('ts', '0')))
        for i, message in enumerate(sorted_messages, 1):
            user = self._clean_user_id(message.get('user', '不明'))
            text = self._clean_message_text(message.get('text', ''))
            formatted_message += f"{i}. {user}: {text}\n"
        
        # LINEに送信
        success = self.line_client.send_message(
            self.config.line_user_id,
            formatted_message
        )
        
        if success:
            print(f"✅ 従来の要約まとめ通知送信成功: {len(self.message_cache)}件")
            # 送信済みメッセージIDを記録
            for message in self.message_cache:
                self.message_processor.sent_messages.add(message['ts'])
            # キャッシュをクリア
            self.message_cache.clear()
        else:
            print("❌ 従来の要約まとめ通知送信失敗")
    
    def _load_state(self):
        """状態ファイルから前回の状態を読み込み"""
        try:
            if os.path.exists(self.state_file):
                with open(self.state_file, 'r', encoding='utf-8') as f:
                    state = json.load(f)
                    
                self.last_check_time = state.get('last_check_time')
                
                # 送信済みメッセージIDを復元
                sent_messages = state.get('sent_messages', [])
                self.message_processor.sent_messages = set(sent_messages)
                
                print(f"状態を復元: 最終チェック時刻={self.last_check_time}")
        except Exception as e:
            print(f"状態読み込みエラー: {str(e)}")
            self.last_check_time = None
    
    def _save_state(self):
        """現在の状態をファイルに保存"""
        try:
            state = {
                'last_check_time': self.last_check_time,
                'sent_messages': list(self.message_processor.sent_messages),
                'saved_at': datetime.now().isoformat()
            }
            
            with open(self.state_file, 'w', encoding='utf-8') as f:
                json.dump(state, f, ensure_ascii=False, indent=2)
                
        except Exception as e:
            print(f"状態保存エラー: {str(e)}")
    
    def send_test_message(self):
        """テストメッセージを送信"""
        test_message = f"🧪 テスト通知\n\n時刻: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\nモード: {self.config.notification_mode}"
        
        success = self.line_client.send_message(
            self.config.line_user_id,
            test_message
        )
        
        if success:
            print("テストメッセージ送信成功")
        else:
            print("テストメッセージ送信失敗")
        
        return success
    
    def get_status(self) -> Dict:
        """現在の状態を取得"""
        return {
            'mode': self.config.notification_mode,
            'running': self.running,
            'last_check_time': self.last_check_time,
            'cached_messages': len(self.message_cache),
            'sent_messages_count': len(self.message_processor.sent_messages)
        }
