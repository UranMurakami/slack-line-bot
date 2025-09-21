# Slack → LINE 要約通知ツール

Slackのメッセージを自動で取得・要約してLINEに送信するツールです。無料プランでの運用を想定し、コストを抑えた設計になっています。

## 🎯 主な機能

- **即通知モード**: Slackメッセージを受信したら即座にLINEに送信
- **まとめ通知モード**: 指定した間隔でメッセージをまとめて送信
- **AI要約機能**: OpenAI APIを使用してメッセージを自動要約（オプション）
- **重複防止**: 同じメッセージを複数回送信しない
- **無料中心運用**: Slack・LINEの無料プランで動作

## 📋 必要な準備

### 1. Slack Botの作成

1. [Slack API](https://api.slack.com/) にアクセス
2. 「Create New App」→「From scratch」を選択
3. アプリ名を入力（例: "Slack-LINE-Bot"）
4. ワークスペースを選択
5. 左メニューから「OAuth & Permissions」を選択
6. 「Scopes」セクションで以下の権限を追加：
   - `channels:history` - パブリックチャンネルのメッセージを読み取り
   - `groups:history` - プライベートチャンネルのメッセージを読み取り
   - `im:history` - ダイレクトメッセージを読み取り
   - `mpim:history` - グループダイレクトメッセージを読み取り
7. 「Install to Workspace」をクリック
8. **Bot User OAuth Token**（`xoxb-`で始まる）をコピー

### 2. チャンネルIDの取得

1. Slackで対象のチャンネルを開く
2. チャンネル名をクリック → 「About」→「More」→「Copy link」
3. リンクから `C` で始まる部分がチャンネルIDです
   例: `https://yourworkspace.slack.com/archives/C1234567890`
   → チャンネルID: `C1234567890`

### 3. LINE公式アカウントの作成

1. [LINE Developers Console](https://developers.line.biz/) にアクセス
2. 「Create」をクリック
3. プロバイダーを作成（初回のみ）
4. チャンネルを作成：
   - チャンネルタイプ: 「Messaging API」
   - チャンネル名: 任意
   - 説明: 任意
5. 「Messaging API」タブで以下をコピー：
   - **Channel Access Token**（長い文字列）
6. 「QRコード」をスキャンして友達追加
7. ユーザーIDを取得：
   - Webhook URLの設定画面で「Verify」をクリック
   - または、メッセージを送信してログから確認

### 4. OpenAI APIキーの取得（AI要約機能を使用する場合）

1. [OpenAI Platform](https://platform.openai.com/) にアクセス
2. アカウントを作成またはログイン
3. 「API Keys」セクションで新しいAPIキーを作成
4. 生成されたAPIキーをコピー（`sk-`で始まる文字列）
5. 使用料金に注意（GPT-3.5-turboは比較的安価）

### 5. LINEユーザーIDの取得

1. LINE公式アカウントにメッセージを送信
2. [LINE Developers Console](https://developers.line.biz/) → 作成したチャンネル → 「Messaging API」タブ
3. 「Webhook settings」の「Response」でメッセージログを確認
4. 送信者の「userId」をコピー

## 🚀 インストール・設定

### 1. 依存関係のインストール

```bash
pip install -r requirements.txt
```

### 2. 環境変数の設定

`config.env.example` をコピーして `config.env` を作成：

```bash
cp config.env.example config.env
```

`config.env` を編集して、取得した値を設定：

```env
# Slack設定
SLACK_BOT_TOKEN=xoxb-your-actual-slack-bot-token
SLACK_CHANNEL_ID=C1234567890

# LINE設定
LINE_CHANNEL_ACCESS_TOKEN=your-actual-line-channel-access-token
LINE_USER_ID=your-actual-line-user-id

# 通知設定
NOTIFICATION_MODE=batch  # instant または batch
BATCH_INTERVAL=5  # 分単位（まとめ通知時）
MAX_MESSAGES=10  # 一度に取得するメッセージ数
```

## 🎮 使用方法

### 基本実行

```bash
python main.py
```

### コマンドオプション

```bash
# アプリケーションを開始
python main.py

# 現在の状態を表示
python main.py status

# テストメッセージを送信
python main.py test

# ヘルプを表示
python main.py help
```

## ⚙️ 設定オプション

### 通知モード

- **instant**: 即通知モード
  - Slackメッセージを受信したら即座にLINEに送信
  - リアルタイム性が高い
  - LINE送信回数が多い

- **batch**: まとめ通知モード（推奨）
  - 指定した間隔でメッセージをまとめて送信
  - LINE送信回数を削減
  - 無料プランに最適

### 設定項目

| 項目 | 説明 | デフォルト値 |
|------|------|-------------|
| `NOTIFICATION_MODE` | 通知モード | `batch` |
| `BATCH_INTERVAL` | まとめ通知の間隔（分） | `5` |
| `MAX_MESSAGES` | 一度に取得するメッセージ数 | `10` |
| `USE_AI_SUMMARY` | AI要約機能を使用するか | `false` |
| `OPENAI_API_KEY` | OpenAI APIキー | なし |
| `AI_MODEL` | 使用するAIモデル | `gpt-3.5-turbo` |

## 📊 動作確認

### 1. 接続テスト

```bash
python main.py test
```

### 2. 状態確認

```bash
python main.py status
```

### 3. ログ確認

アプリケーション実行中に以下の情報が表示されます：

- 接続テスト結果
- メッセージ取得状況
- 送信成功/失敗の通知

## 🔧 トラブルシューティング

### よくある問題

#### 1. Slack接続エラー
```
❌ Slack接続に失敗しました
```
**解決方法:**
- Bot Tokenが正しいか確認
- 必要な権限（`channels:history`など）が付与されているか確認
- ワークスペースにインストールされているか確認

#### 2. LINE送信エラー
```
❌ LINE送信エラー: Invalid user id
```
**解決方法:**
- ユーザーIDが正しいか確認
- LINE公式アカウントに友達追加されているか確認
- Channel Access Tokenが正しいか確認

#### 3. メッセージが取得されない
**解決方法:**
- チャンネルIDが正しいか確認
- Botがそのチャンネルに参加しているか確認
- チャンネルがプライベートの場合、適切な権限があるか確認

#### 4. 重複メッセージが送信される
**解決方法:**
- `notification_state.json` ファイルを削除して再起動
- アプリケーションを正常に停止（Ctrl+C）してから再起動

### ログファイル

- `notification_state.json`: 送信済みメッセージの管理
- コンソール出力: 実行状況とエラー情報

## 🤖 AI要約機能

### 機能概要

AI要約機能を使用すると、複数のSlackメッセージを自動で要約して、より読みやすい形式でLINEに送信できます。

### 有効化方法

1. `config.env`で以下の設定を行う：
   ```env
   USE_AI_SUMMARY=true
   OPENAI_API_KEY=your-actual-openai-api-key
   AI_MODEL=gpt-3.5-turbo
   ```

2. アプリケーションを再起動

### AI要約の特徴

- **複数メッセージを要約**: 2件以上のメッセージがある場合のみAI要約を使用
- **重要なポイントを抽出**: 会話の要点、決定事項、質問などを整理
- **日本語対応**: 日本語での自然な要約を生成
- **フォールバック機能**: AI要約が失敗した場合は従来の要約に自動切り替え

### 使用例

**従来の要約**:
```
📢 Slack通知まとめ (5件)
⏰ 2024-01-15 14:30:00
==============================

1. 👤 ユーザーA (14:25:00)
   💬 明日の会議について確認したいです

2. 👤 ユーザーB (14:26:00)
   💬 14:00から会議室で行います

...
```

**AI要約**:
```
🤖 AI要約通知 (5件)
⏰ 2024-01-15 14:30:00
==============================

📝 要約:
• 明日の会議の詳細確認が行われました
• 会議時間: 14:00開始
• 会議場所: 会議室
• 参加者への連絡が完了
• 資料準備の確認が必要

📋 詳細メッセージ:
1. 👤 ユーザーA: 明日の会議について確認したいです
2. 👤 ユーザーB: 14:00から会議室で行います
...
```

### コストについて

- **GPT-3.5-turbo**: 比較的安価（約$0.0015/1Kトークン）
- **使用量**: メッセージ数と長さに依存
- **目安**: 月100回の要約で約$1-3程度

## 💡 運用のコツ

### 無料プランでの最適化

1. **まとめ通知モードを使用**
   - LINE無料プラン（1,000通/月）の制限内で運用
   - 5-10分間隔でのまとめ通知がおすすめ

2. **メッセージ数制限**
   - `MAX_MESSAGES`を10-20件に設定
   - 大量のメッセージがあるチャンネルでは注意

3. **重要メッセージのみ通知**
   - 即通知モードは重要なチャンネルのみに限定
   - フィルタリング機能の追加を検討

### セキュリティ

- Bot TokenやAccess Tokenは絶対に公開しない
- `.env`ファイルは`.gitignore`に追加
- 定期的にトークンを更新

## 📝 ライセンス

このプロジェクトはMITライセンスの下で公開されています。

## 🤝 サポート

問題が発生した場合は、以下の情報を含めてお問い合わせください：

1. エラーメッセージの詳細
2. 使用している設定（機密情報は除く）
3. 実行環境（OS、Pythonバージョンなど）

---

**注意**: このツールは無料プランでの運用を想定していますが、大量のメッセージや高頻度の送信により制限に達する可能性があります。運用状況に応じて設定を調整してください。
