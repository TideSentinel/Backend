import requests
import re
import json

def fetch_baidu_hot():
    """
    抓取百度热搜数据 (从页面内嵌数据中提取)
    """
    url = "https://top.baidu.com/board?tab=realtime"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    }

    try:
        # 1. 获取完整的网页源码
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        html_content = response.text
        
        # 2. 正则表达式匹配页面中的嵌入式数据 (在 s-data 中)
        match = re.search(r'<!--s-data:(\{.*?\})-->', html_content, re.S)
        if not match:
            print("未能找到百度热搜数据节点")
            return []

        # 3. 解析提取出的 JSON 字符串
        json_str = match.group(1)
        data_obj = json.loads(json_str)

        # 4. 数据提取与过滤 (对应 TS 的 cards[0].content.filter(!isTop).map)
        cards = data_obj.get("data", {}).get("cards", [])
        if not cards:
            return []

        # 获取第一个卡片的内容（即实时热搜）
        content = cards[0].get("content", [])
        
        result = []
        for item in content:
            # 过滤掉置顶项 (isTop: True)
            if item.get("isTop"):
                continue

            result.append({
                "id": item.get("rawUrl"),
                "title": item.get("word"),
                "url": item.get("rawUrl"),
                "extra": {
                    "hover": item.get("desc"),
                }
            })
            
        return result

    except Exception as e:
        print(f"获取百度热搜失败: {e}")
        return []
