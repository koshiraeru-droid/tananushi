
## v6（伏線）の環境変数（Vercel → Settings → Environment Variables）
公開リポジトリなので、秘密にしたいものはここに置かず環境変数で渡す。
- `FUKUSEN_PASS_HASH` … メンバーサイトの合言葉のハッシュ。`python3 -c "import hashlib;print(hashlib.sha256(b'fukusen-members-v1:合言葉').hexdigest())"`
- `FUKUSEN_SLACK` … Slack の共有招待リンク（/members/go/slack から転送）
- `FUKUSEN_ZOOM` … いつでも使える Zoom の部屋の URL（/members/go/zoom から転送）
- `TANANUSHI_MAIL` … 連絡先メール（build 時）
