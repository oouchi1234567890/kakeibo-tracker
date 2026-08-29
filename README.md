# Kakeibo Tracker

個人用の家計簿アプリです。毎月の収支を見える化し、予算内で生活できているか、そして無駄遣いがないかを把握できるように設計しています。

このアプリは「バイブコーディング」で作成した個人用のプロジェクトです。

## 概要

- 月ごとの予算管理
- 支出・収入の記録と一覧管理
- 予算対実績の確認
- 収支の傾向分析と比較グラフ
- SQLite によるローカル保存
- CSV でのバックアップと復元

## 技術構成
- Python + Streamlit
- SQLite（ローカルファイル）
- グラフ: pandas + plotly

詳しい技術選定の経緯は [docs/tech-decision.md](docs/tech-decision.md)、機能一覧・実装履歴は [docs/roadmap.md](docs/roadmap.md) を参照してください。

## 技術要件

| 項目 | バージョン等 |
|---|---|
| Python | 3.13.14 |
| streamlit | 1.61.1 |
| pandas | 3.0.5 |
| plotly | 6.9.0 |
| DB | SQLite（Python標準の `sqlite3` モジュール） |
| 動作環境 | ローカルWebアプリ（Windows、ブラウザで利用、認証なし） |

依存パッケージは [requirements.txt](requirements.txt) にまとめています。仮想環境は `.venv` に作成済みで、追加インストールする場合は以下を実行してください。
```powershell
cd C:\claude\my-app
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 使用ライブラリのライセンス

いずれも個人利用について制限のない、パーミッシブなオープンソースライセンスです。

| 項目 | ライセンス | 個人利用可否 | 根拠リンク |
|---|---|---|---|
| Python | PSF License Version 2 | 可（著作権表示の保持のみ条件） | [Python公式: License](https://docs.python.org/3/license.html) |
| streamlit | Apache License 2.0 | 可 | [streamlit公式リポジトリ: LICENSE](https://github.com/streamlit/streamlit/blob/develop/LICENSE) |
| pandas | BSD 3-Clause License | 可 | [pandas公式リポジトリ: LICENSE](https://github.com/pandas-dev/pandas/blob/main/LICENSE) |
| plotly | MIT License | 可 | [plotly.py公式リポジトリ: LICENSE.txt](https://github.com/plotly/plotly.py/blob/master/LICENSE.txt) |
| SQLite | パブリックドメイン | 可（制限なし） | [SQLite公式: Copyright](https://sqlite.org/copyright.html) |

いずれも商用・非商用を問わず自由に使用・改変・配布が可能なライセンスであり、本アプリのような個人での非公開利用（自分専用・配布なし）であれば追加の許諾やライセンス費用は不要です。

## 起動・終了方法

**起動（簡単）:** `起動.bat` をダブルクリックしてください。

**起動（手動）:**
```powershell
cd C:\claude\my-app
.venv\Scripts\python.exe -m streamlit run app.py
```
いずれの方法でも自動的にブラウザが開きます（開かない場合は `http://localhost:8501` に手動アクセス）。

**終了:** アプリを起動しているターミナルで `Ctrl + C`

## 画面構成（左サイドバー）

| ページ | 説明 |
|---|---|
| 🏠 ホーム | DB接続状態の確認 |
| 🏷️ カテゴリ管理 | 支出・収入カテゴリの追加/編集/削除 |
| 💴 収支記録 | 取引の登録・一覧・絞り込み・編集・削除 |
| 🎯 予算設定 | 月ごと・カテゴリ別に予算額を設定 |
| 📊 ダッシュボード | 今月の収支サマリーと予算対実績 |
| 📈 傾向グラフ | 支出の月次推移・過去比較 |
| 💾 バックアップ | データのバックアップ・CSVエクスポート・CSVからの復元（リストア） |

## 簡単な使い方の流れ
1. **月初**: 「予算設定」で今月の予算を決める（前月コピーが便利）
2. **日々**: 支出・収入が発生するたびに「収支記録」で入力
3. **随時**: 「ダッシュボード」で予算消化状況をチェック
4. **月末**: 「傾向グラフ」で先月・過去平均と比較し、無駄遣いがなかったか振り返る
5. **定期的に**: 「バックアップ」からSQLiteファイルをコピーして保管

## データの復元（CSVリストア）
「バックアップ」ページでは、SQLiteファイルを丸ごと戻す方法のほかに、CSVからカテゴリ・取引・予算を復元することもできます。

- カテゴリCSVは必須（取引・予算のカテゴリ照合に使うため）、取引・予算CSVは任意
- 検証で問題がなければ、既存データをすべて削除してCSVの内容に置き換える（取り消し不可）
- 日付・金額・カテゴリ参照などに不備があれば復元は中止され、既存データは変更されない

**実行前に必ずSQLiteファイル（`data\kakeibo.db`）をバックアップしてから使ってください。**

## トラブルシューティング

**機能を追加した直後、画面に反映されない・エラーが出る**
→ ブラウザの「Rerun」だけでは反映されないことがあります。ターミナルで `Ctrl+C` して、サーバーを完全に再起動してください。

**起動しようとすると "Port 8501 is not available" と出る**
→ 既に別のターミナルでアプリが起動中です。新しく起動する必要はなく、既存の画面をブラウザで開いてください。

**データが消えてしまった**
→ 「バックアップ」ページの案内に従って保存しておいた `kakeibo.db` ファイルを、`C:\claude\my-app\data\kakeibo.db` の場所に戻してください。CSVのバックアップしかない場合は、「バックアップ」ページの「CSVからの復元（リストア）」から復元できます。

## データの保存場所
`C:\claude\my-app\data\kakeibo.db`（SQLiteファイル1つに全データが入っています）

詳しい操作方法は [docs/manual.md](docs/manual.md) を参照してください。
