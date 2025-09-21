"""
AI要約機能設定スクリプト
OpenAI APIキーの設定とAI要約機能の有効化
"""
import os
import sys

def setup_ai_summary():
    """AI要約機能を設定"""
    
    print("🤖 AI要約機能設定")
    print("=" * 40)
    
    # 設定ファイルの確認
    config_file = 'config.env'
    if not os.path.exists(config_file):
        print("❌ config.envファイルが見つかりません")
        return
    
    print("📋 現在の設定:")
    
    # 現在の設定を読み込み
    with open(config_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    current_use_ai = False
    current_api_key = None
    
    for line in lines:
        if line.startswith('USE_AI_SUMMARY='):
            current_use_ai = line.split('=')[1].strip().split('#')[0].strip().lower() == 'true'
        elif line.startswith('OPENAI_API_KEY='):
            current_api_key = line.split('=')[1].strip().split('#')[0].strip()
    
    print(f"AI要約機能: {'有効' if current_use_ai else '無効'}")
    print(f"OpenAI APIキー: {'設定済み' if current_api_key and current_api_key != 'your-openai-api-key' else '未設定'}")
    print()
    
    # OpenAI APIキーの入力
    if not current_api_key or current_api_key == 'your-openai-api-key':
        print("🔑 OpenAI APIキーを設定してください")
        print("1. https://platform.openai.com/ にアクセス")
        print("2. アカウントを作成またはログイン")
        print("3. API Keysページで新しいキーを作成")
        print("4. 生成されたキー（sk-で始まる）をコピー")
        print()
        
        api_key = input("OpenAI APIキーを入力してください: ").strip()
        
        if not api_key:
            print("❌ APIキーが入力されていません")
            return
        
        if not api_key.startswith('sk-'):
            print("⚠️  APIキーは 'sk-' で始まる必要があります")
            confirm = input("続行しますか？ (y/N): ").strip().lower()
            if confirm != 'y':
                return
    else:
        api_key = current_api_key
        print(f"✅ 既存のAPIキーを使用: {api_key[:10]}...")
    
    # 設定を更新
    updated_lines = []
    for line in lines:
        if line.startswith('USE_AI_SUMMARY='):
            updated_lines.append('USE_AI_SUMMARY=true  # AI要約を使用するかどうか\n')
        elif line.startswith('OPENAI_API_KEY='):
            updated_lines.append(f'OPENAI_API_KEY={api_key}  # OpenAI APIキー（AI要約使用時のみ必要）\n')
        else:
            updated_lines.append(line)
    
    # ファイルに書き込み
    with open(config_file, 'w', encoding='utf-8') as f:
        f.writelines(updated_lines)
    
    print("✅ 設定を更新しました")
    print()
    
    # AI要約機能のテスト
    print("🧪 AI要約機能をテスト中...")
    try:
        from ai_summarizer import AISummarizer
        
        ai_summarizer = AISummarizer(api_key)
        if ai_summarizer.test_connection():
            print("✅ AI要約機能のテストが成功しました")
        else:
            print("❌ AI要約機能のテストに失敗しました")
            return
            
    except Exception as e:
        print(f"❌ AI要約機能のテストエラー: {str(e)}")
        return
    
    print()
    print("🎉 AI要約機能の設定が完了しました！")
    print()
    print("📱 使用方法:")
    print("1. アプリケーションを再起動してください")
    print("2. 複数のメッセージがある場合、AI要約が適用されます")
    print("3. 単一メッセージの場合は従来の要約が使用されます")
    print()
    print("💰 コスト情報:")
    print("- GPT-3.5-turbo: 約$0.0015/1Kトークン")
    print("- 目安: 月100回の要約で約$1-3程度")

if __name__ == "__main__":
    setup_ai_summary()
