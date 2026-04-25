import requests

def fetch_douban_hot_movies():
    # 1. 配置请求头
    # 豆瓣的 rexxar 接口对 Referer 校验严格，必须伪装成浏览器请求
    url = "https://m.douban.com/rexxar/api/v2/subject/recent_hot/movie"
    headers = {
        "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 14_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0.3 Mobile/15E148 Safari/604.1",
        "Referer": "https://movie.douban.com/",
        "Accept": "application/json, text/plain, */*",
    }

    try:
        # 2. 发起请求
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # 3. 解析数据
        data = response.json()
        items = data.get("items", [])
        
        result = []
        for movie in items:
            # 对应原代码的逻辑：以 " / " 分割字符串，取前 3 个元素
            # 例如: "2023 / 美国 / 剧情 / 奥本海默" -> "2023 / 美国 / 剧情"
            subtitle = movie.get("card_subtitle", "")
            subtitle_parts = subtitle.split(" / ")
            info_short = " / ".join(subtitle_parts[:3])

            result.append({
                "id": movie.get("id"),
                "title": movie.get("title"),
                "url": f"https://movie.douban.com/subject/{movie.get('id')}",
                "extra": {
                    "info": info_short,
                    "hover": subtitle,
                }
            })
            
        return result

    except Exception as e:
        print(f"获取豆瓣电影失败: {e}")
        return []
