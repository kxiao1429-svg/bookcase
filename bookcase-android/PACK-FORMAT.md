# 带用户 ID 的阅读进度清单

书单包的打包方式不变：仍然是书 + `书单.txt`（或 booklist.json）那一套。
只是在 zip 里**额外放一个 `bookcase-progress.json`**，记录这包书的进度和用户 ID。

## 用户 ID
- 形状：`BC-XXXX-XXXX-XXXX-XXX`，最后 3 位校验位
- 字母表：`ABCDEFGHJKLMNPQRSTUVWXYZ23456789`
- 校验：`SHA-256(前12位 + "|bookcase-id-v1")` 前 3 字节对 32 取模
- 设置页生成/复制/手动填写；手填必须通过格式和校验位
- 接口：`GET /api/user-id`、`POST /api/user-id`（`{generate:true}` 或 `{id:"BC-..."}`）

## 进度清单
`GET /api/progress/export`（可加 `?list=<书单ID>` 只导出该书的成员）：

```json
{
  "format": "bookcase-progress",
  "version": 1,
  "userId": "BC-XXXX-XXXX-XXXX-XXX",
  "exportedAt": 1790000000,
  "scope": "all",
  "books": [
    { "hash": "文件哈希", "title": "书名", "author": "作者", "format": "epub",
      "progress": 42, "status": "reading", "cfi": "阅读位置", "updatedAt": 1790000000 }
  ]
}
```

## 书单包 zip

```
书单名/
  书1.epub
  书2.pdf
  bookcase-progress.json   ← 新增的进度清单
  书单.txt                 ← 原来的说明，格式不变
```

导入：

1. 按原来的方式解压、扫描、建书单（这一步不变）。
2. 读 `bookcase-progress.json`，`POST /api/progress/import`，body `{"data": 清单}`。
3. 返回 `idMatched:false` 时不要改任何进度，书按新书处理；
   `idMatched:true` 时按 哈希 → 书名+作者 → 书名 匹配并写入进度。

导出：打包时调用 `GET /api/progress/export`（可按书单传 `list`），
把 JSON 原样写成 `bookcase-progress.json` 放进 zip。

**进度清单不负责建书单**，书单仍然按原来的包结构来。

## 应用内
设置 → 用户 ID 与阅读进度：
- 生成/复制/手动填写 ID
- 导出阅读进度（可选某本书单的范围）
- 导入阅读进度（粘贴 JSON；ID 不一致提示按新书处理）
