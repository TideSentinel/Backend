import requests

def fetch_thepaper_hot():
    """
    抓取澎湃新闻热榜数据
    """
    # 1. 配置请求参数
    # 这个接口通常用于侧边栏的“热闻”榜单
    url = "https://cache.thepaper.cn/contentapi/wwwIndex/rightSidebar"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "application/json, text/plain, */*",
        "Referer": "https://www.thepaper.cn/"
    }

    try:
        # 2. 发起请求
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # 3. 解析 JSON 数据
        # 对应 TS 结构: res.data.hotNews
        json_data = response.json()
        hot_news = json_data.get("data", {}).get("hotNews", [])

        # 4. 数据映射 (Mapping)
        result = []
        for item in hot_news:
            cont_id = item.get("contId")
            
            result.append({
                "id": cont_id,
                "title": item.get("name"),
                # 拼接 PC 端链接
                "url": f"https://www.thepaper.cn/newsDetail_forward_{cont_id}",
                # 拼接 移动端链接
                "mobileUrl": f"https://m.thepaper.cn/newsDetail_forward_{cont_id}"
            })
            
        return result

    except Exception as e:
        print(f"获取澎湃新闻失败: {e}")
        return []
