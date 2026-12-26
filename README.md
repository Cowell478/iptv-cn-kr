# 中韩高清直播

将以下链接作为 M3U 网络播放列表导入 VLC 或 IPTV 播放器。

https://raw.githubusercontent.com/Cowell478/iptv-cn-kr/main/public/live.m3u

每天北京时间约 04:23 复检，也可在 Actions 手动运行。首次列表由本机检测生成。后续使用 GitHub 美国节点，地区限制及网络状况会影响可用频道。只保留成功解码且至少 1280×720 的视频，达到 3840×2160 才归入 4K。多码率源的实际播放清晰度由播放器选择。检测仅代表当时的画面尺寸。

候选来自 [iptv-org 中国](https://github.com/iptv-org/iptv/blob/master/streams/cn.m3u) 和 [韩国](https://github.com/iptv-org/iptv/blob/master/streams/kr.m3u)。仓库只保存链接，播放器直连来源。请仅使用有权观看的频道。

在 channels.tsv 中按国家、频道 ID、名称、HTTPS 直播地址顺序添加授权源，字段以制表符隔开。相同 ID 采用首个通过检测的源。本地安装 Python 3 和 FFmpeg 后运行 python3 build.py。

## 流畅优选

https://cowell478.github.io/iptv-cn-kr/public/smooth.m3u

此列表按本机网络实测手动维护。CGTN 选择固定 720p 版本，减少高码率占用。原有的 live.m3u 仍按每天的 GitHub Actions 检测刷新。两份列表的播放器均直连电视台或 CDN，实际表现取决于观看网络。

有 FFmpeg 的电脑可在仓库根目录执行 python3 smooth.py，复测 smooth.tsv 中的候选。要求同时取得音视频，40 秒内读到至少 29 秒媒体且没有 FFmpeg 错误。任一地区全部失败则保留上次列表。
