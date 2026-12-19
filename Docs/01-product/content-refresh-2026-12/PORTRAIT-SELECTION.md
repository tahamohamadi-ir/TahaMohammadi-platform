# Portrait Selection Candidates (`D:\Taha Mohamamdi\Personal\Myself_pics`)

The landing page Hero and `/about/` page both support a crisp, optional portrait image (`WebP ≤ 35 KB`, `480×480` or `640×800`) without breaking layout when omitted.

Before uploading a portrait to the CMS media library, please pick one preferred photo from your folder:

| Filename | Size | Notes |
|---|---|---|
| `IMG_0863.JPG` | 1.37 MB | High-res candidate |
| `IMG_2672.JPG` | 119 KB | Compact candidate |
| `IMG_2963.JPG` | 81 KB | Compact candidate |
| `IMG_2965.JPG` | 1.58 MB | High-res candidate |
| `IMG_3003.JPG` | 122 KB | Compact candidate |
| `IMG_4262.JPG` | 218 KB | Medium candidate |
| `IMG_4999.JPG` | 1.62 MB | High-res candidate |
| `IMG_7464.JPG` | 2.15 MB | High-res candidate |
| `photo_2025-12-14_06-31-39.jpg` | 78 KB | Telegram/web-sized |
| `photo_2025-12-14_06-31-41.jpg` | 52 KB | Telegram/web-sized |

Once selected, convert to WebP (`≤ 35 KB`), compute SHA-256, and upload via:

```powershell
uv run python -m tools.taha_cms_mcp.cli media-upload `
  --file "<converted-portrait.webp>" `
  --title "Taha Mohammadi Portrait" `
  --alt-fa "پرتره طه محمدی" `
  --alt-en "Portrait of Taha Mohammadi"
```
