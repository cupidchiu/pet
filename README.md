# 暖爪宠物洗护店

这是一个 Next.js App Router 项目，由原来的静态 `index.html` 页面迁移而来。

## 启动

```bash
npm install
npm run dev
```

打开 `http://localhost:3000` 查看页面。

开发服务使用独立的 `.next-dev` 缓存目录，避免和 `npm run build` 生成的 `.next` 目录互相覆盖。

## 常用命令

```bash
npm run lint
npm run build
npm audit
```

## 主要目录

- `app/page.js`：首页和交互逻辑
- `app/globals.css`：全局样式
- `public/carousel_output/`：到店指引图片资源
- `make_carousel.py`：原有轮播图生成脚本
