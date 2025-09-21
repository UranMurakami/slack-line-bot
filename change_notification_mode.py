"""
通知モード変更スクリプト
即通知モードとまとめ通知モードを簡単に切り替え
"""
import os
import sys

def change_notification_mode():
    """通知モードを変更"""
    
    print("🔧 通知モード変更ツール")
    print("=" * 40)
    
    # 現在の設定を確認
    config_file = 'config.env'
    if not os.path.exists(config_file):
        print("❌ config.envファイルが見つかりません")
        return
    
    # 現在の設定を読み込み
    with open(config_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    current_mode = None
    for line in lines:
        if line.startswith('NOTIFICATION_MODE='):
            current_mode = line.split('=')[1].strip().split('#')[0].strip()
            break
    
    print(f"現在の通知モード: {current_mode}")
    print()
    
    # モード選択
    print("📋 通知モードを選択してください:")
    print("1. instant - 即通知モード（Slackメッセージを受信したら即座にLINEに送信）")
    print("2. batch   - まとめ通知モード（指定した間隔でメッセージをまとめて送信）")
    print()
    
    while True:
        choice = input("選択 (1 または 2): ").strip()
        
        if choice == '1':
            new_mode = 'instant'
            break
        elif choice == '2':
            new_mode = 'batch'
            break
        else:
            print("❌ 1 または 2 を入力してください")
    
    # 設定を更新
    updated_lines = []
    for line in lines:
        if line.startswith('NOTIFICATION_MODE='):
            updated_lines.append(f'NOTIFICATION_MODE={new_mode}  # instant または batch\n')
        else:
            updated_lines.append(line)
    
    # ファイルに書き込み
    with open(config_file, 'w', encoding='utf-8') as f:
        f.writelines(updated_lines)
    
    print(f"✅ 通知モードを {new_mode} に変更しました")
    
    # モードの説明
    if new_mode == 'instant':
        print("\n📱 即通知モードの特徴:")
        print("- Slackメッセージを受信したら即座にLINEに送信")
        print("- リアルタイム性が高い")
        print("- LINE送信回数が多い（無料プランの制限に注意）")
        print("- 各メッセージが個別に送信される")
    else:
        print("\n📱 まとめ通知モードの特徴:")
        print("- 指定した間隔でメッセージをまとめて送信")
        print("- LINE送信回数を削減")
        print("- 無料プランに最適")
        print("- メッセージがまとめて送信される")
    
    print("\n🚀 変更を反映するには、アプリケーションを再起動してください")

if __name__ == "__main__":
    change_notification_mode()
