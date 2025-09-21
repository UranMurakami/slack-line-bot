"""
ngrok認証トークン設定スクリプト
認証トークンの取得と設定をガイド
"""
import subprocess
import os
import sys

def setup_ngrok_auth():
    """ngrok認証トークンの設定"""
    
    print("🔑 ngrok認証トークン設定")
    print("=" * 50)
    
    print("📋 ステップ1: ngrokアカウントの作成")
    print("1. https://ngrok.com/ にアクセス")
    print("2. 'Sign up' でアカウントを作成")
    print("3. メールアドレスとパスワードを入力")
    print("4. メール認証を完了")
    
    print("\n📋 ステップ2: 認証トークンの取得")
    print("1. ngrokアカウントにログイン")
    print("2. 'Your Authtoken' ページにアクセス")
    print("3. 認証トークンをコピー")
    print("4. 長い文字列（例: 2abc123def456ghi789jkl012mno345pqr678）")
    
    print("\n📋 ステップ3: 認証トークンの設定")
    print("1. コマンドラインで実行:")
    print("   ngrok config add-authtoken YOUR_AUTH_TOKEN")
    print("2. エラーが表示されなければ設定完了")
    
    # 認証トークンの入力
    print("\n🔧 認証トークンを設定します")
    auth_token = input("認証トークンを入力してください: ").strip()
    
    if not auth_token:
        print("❌ 認証トークンが入力されていません")
        return False
    
    try:
        # ngrok認証トークンを設定
        result = subprocess.run(
            ['ngrok', 'config', 'add-authtoken', auth_token],
            capture_output=True,
            text=True,
            check=True
        )
        
        print("✅ 認証トークンの設定が完了しました")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ 認証トークンの設定に失敗しました: {e}")
        print(f"エラー出力: {e.stderr}")
        return False
    except FileNotFoundError:
        print("❌ ngrokが見つかりません")
        print("ngrokをインストールしてください: https://ngrok.com/")
        return False
    except Exception as e:
        print(f"❌ 予期しないエラー: {str(e)}")
        return False

def test_ngrok_connection():
    """ngrok接続をテスト"""
    print("\n🧪 ngrok接続をテスト中...")
    
    try:
        # ngrokのバージョンを確認
        result = subprocess.run(
            ['ngrok', 'version'],
            capture_output=True,
            text=True,
            check=True
        )
        
        print(f"✅ ngrokバージョン: {result.stdout.strip()}")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ ngrok接続テストに失敗: {e}")
        return False
    except FileNotFoundError:
        print("❌ ngrokが見つかりません")
        return False

def main():
    """メイン関数"""
    print("🚀 ngrok認証トークン設定ツール")
    print("=" * 50)
    
    # ngrokの接続をテスト
    if not test_ngrok_connection():
        print("\n📋 ngrokのインストール手順:")
        print("1. https://ngrok.com/ にアクセス")
        print("2. 'Download' でngrokをダウンロード")
        print("3. 解凍して適切な場所に配置")
        print("4. 環境変数PATHに追加（オプション）")
        return
    
    # 認証トークンの設定
    if setup_ngrok_auth():
        print("\n🎉 設定完了！")
        print("次のステップ:")
        print("1. ngrok http 8000 でトンネルを作成")
        print("2. python start_webhook_server.py でサーバーを起動")
    else:
        print("\n❌ 設定に失敗しました")
        print("手動で設定してください:")

if __name__ == "__main__":
    main()
