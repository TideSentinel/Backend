import requests
import re

def fetch_zhihu_hot():
    # 1. 配置请求参数
    url = "https://www.zhihu.com/api/v3/feed/topstory/hot-list-web?limit=20&desktop=true"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    try:
        # 2. 发起请求
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # 检查请求是否成功
        data = response.json().get("data", [])

        # 3. 数据清洗与转换 (对应原代码的 map 操作)
        result = []
        for item in data:
            target = item.get("target", {})
            link_url = target.get("link", {}).get("url", "")
            
            # 使用正则表达式提取末尾数字 ID
            match = re.search(r"(\d+)$", link_url)
            item_id = match.group(1) if match else link_url

            # 构造格式化后的字典
            formatted_item = {
                "id": item_id,
                "title": target.get("title_area", {}).get("text", ""),
                "extra": {
                    "info": target.get("metrics_area", {}).get("text", ""),
                    "hover": target.get("excerpt_area", {}).get("text", ""),
                },
                "url": link_url
            }
            result.append(formatted_item)
            
        return result

    except Exception as e:
        print(f"抓取失败: {e}")
        return []
