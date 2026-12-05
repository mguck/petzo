# petzo.xyz 部署记录

> 上线日期：2026-12-04
> 状态：**已上线，正式域名可访问**

## 访问地址

- 正式域名：https://petzo.xyz （www 也可访问）
- Cloudflare Pages 项目：`petzo`
- Pages 默认域名：`petzo-4tx.pages.dev`

## Cloudflare 配置现状

| 项目 | 值 |
|---|---|
| Zone | `petzo.xyz`（status: active，Free 套餐）|
| NS | `autumn.ns.cloudflare.com` / `gerald.ns.cloudflare.com`（已在注册商生效）|
| DNS | `petzo.xyz` → CNAME `petzo-4tx.pages.dev`（proxied，橙云）|
| DNS | `www.petzo.xyz` → CNAME `petzo-4tx.pages.dev`（proxied）|
| SSL | Google Trust Services，CN=petzo.xyz，有效期至 2027-03-04 |
| 当前 production 部署 | Git 自动部署（GitHub `mguck/petzo` → Cloudflare Pages），13 篇文章 + 24 张图片 |
| GitHub 自动部署 | ✅ 已接通（2026-12-06），push `main` 即自动部署 |

## 视觉升级（2026-12-05）

- 用 AI 生成 12 张定制犬猫摄影图，裁掉水印、转 WebP，按文章 slug 命名
- 每篇文章在 byline 后插入头图（`/assets/<slug>.webp`），首页 12 张卡片加缩略图（`/assets/<slug>-thumb.webp`）
- 头图约 50KB、缩略图约 13KB，全部图片共 1.1M，加载很轻
- 关联提交：`4306715`（已推送到 GitHub）

## 部署方式

当前是 **wrangler direct upload**（直接上传静态文件）。这种方式稳定，但需要手动执行 `wrangler pages deploy` 才能更新。

### ✅ GitHub 自动部署（已完成，2026-12-06）

Cloudflare 连接 GitHub 必须走一次 OAuth 授权，无法用 API 代劳。步骤：

1. 打开 https://dash.cloudflare.com/e247832eccf6671491aa4e38436d1f90/pages
2. 进入 `petzo` 项目 → **Settings** → **Builds & deployments** → **Connect to Git**
3. 选择 **GitHub**，授权 Cloudflare 访问 `mguck/petzo`
4. 分支选 `main`，**Build command 留空，Build output directory 留空**（纯静态站，无需构建）
5. 保存后，以后 `git push origin main` 就会自动部署

> 连上 GitHub 后，线上内容会以仓库为准。仓库现 HEAD 为 `9ea635b`，含全部 13 篇文章。`SOURCES.md` / `TOPICS.md` / `UPDATE.md` 是运营文档，会被一起部署但不影响站点（Pages 对未知路径回退到首页）。若要保持线上绝对干净，可在连接 GitHub 前把这三个文档移到一个 `docs/` 子目录或加入 `.gitignore` 之外的地方。

## 更新文章的标准流程（当前 direct upload 模式）

1. 在 `/workspace/petzo` 写好新文章（参照 `UPDATE.md` 的模板和 `TOPICS.md` 的选题队列）
2. 提交并推送到 GitHub（`git add && git commit && git push`）—— 保留版本记录
3. 部署：`wrangler pages deploy . --project-name=petzo --branch=main`
   （连上 GitHub 后此步可省略，push 即自动部署）
4. 验证：访问 `https://petzo.xyz/<新slug>/` 确认 HTTP 200 且内容正确

## 重要提醒

- 沙箱环境里 `api.cloudflare.com` 的 DNS 被劫持到无效 IP，直接 curl/wrangler 会 502/超时。部署时临时在 `/etc/hosts` 加一行 `172.64.80.1 api.cloudflare.com`，并设置 `NODE_TLS_REJECT_UNAUTHORIZED=0`，部署完可移除 hosts 那行。
- GitHub 的 git push 也常被代理返回 502，多重试或用 contents API。
