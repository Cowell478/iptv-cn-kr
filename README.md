# 中韩高清直播

将以下链接作为 M3U 网络播放列表导入 VLC 或 IPTV 播放器。

https://raw.githubusercontent.com/Cowell478/iptv-cn-kr/main/public/live.m3u

每天北京时间约 04:23 复检，也可在 Actions 手动运行。首次列表由本机检测生成。后续使用 GitHub 美国节点，地区限制及网络状况会影响可用频道。只保留成功解码且至少 1280×720 的视频，达到 3840×2160 才归入 4K。多码率源的实际播放清晰度由播放器选择。检测仅代表当时的画面尺寸。

候选来自 [iptv-org 中国](https://github.com/iptv-org/iptv/blob/master/streams/cn.m3u) 和 [韩国](https://github.com/iptv-org/iptv/blob/master/streams/kr.m3u)。仓库只保存链接，播放器直连来源。请仅使用有权观看的频道。

在 channels.tsv 中按国家、频道 ID、名称、HTTPS 直播地址顺序添加授权源，字段以制表符隔开。相同 ID 采用首个通过检测的源。本地安装 Python 3 和 FFmpeg 后运行 python3 build.py。
