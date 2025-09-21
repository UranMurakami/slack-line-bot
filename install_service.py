"""
Windowsサービス化スクリプト
アプリケーションをWindowsサービスとして登録
"""
import os
import sys
import subprocess

def install_service():
    """Windowsサービスとしてインストール"""
    
    print("🔧 Windowsサービス化")
    print("=" * 40)
    
    # 管理者権限チェック
    try:
        import ctypes
        if not ctypes.windll.shell32.IsUserAnAdmin():
            print("❌ 管理者権限が必要です")
            print("PowerShellを管理者として実行してください")
            return False
    except:
        print("⚠️  管理者権限の確認に失敗しました")
    
    print("📋 サービス化の手順:")
    print("1. NSSM (Non-Sucking Service Manager) をインストール")
    print("2. サービスを登録")
    print("3. サービスを開始")
    print()
    
    # NSSMのダウンロード
    nssm_url = "https://nssm.cc/release/nssm-2.24.zip"
    print(f"NSSMダウンロード: {nssm_url}")
    print()
    
    print("💡 手動でのサービス化手順:")
    print("1. NSSMをダウンロードして解凍")
    print("2. コマンドプロンプトを管理者として実行")
    print("3. 以下のコマンドを実行:")
    print(f"   nssm install SlackLineBot \"{sys.executable}\" \"{os.path.abspath('main.py')}\"")
    print("4. サービスを開始:")
    print("   nssm start SlackLineBot")
    print()
    
    print("🔧 サービス管理コマンド:")
    print("- 開始: nssm start SlackLineBot")
    print("- 停止: nssm stop SlackLineBot")
    print("- 削除: nssm remove SlackLineBot confirm")
    
    return True

if __name__ == "__main__":
    install_service()
