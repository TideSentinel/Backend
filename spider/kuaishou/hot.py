import requests
import re
import json
from urllib.parse import quote

def fetch_kuaishou_hot():
    """
    抓取快手热榜数据 (解析 Apollo State 状态机)
    """
    url = "https://www.kuaishou.com/?isHome=1"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Cookie": "did=web_default_did;" # 有时需要一个基础 cookie
    }

    try:
        # 1. 获取网页源码
        response = requests.get(url, headers=headers, timeout=15)
        response.encoding = 'utf-8'
        html_content = response.text

        # 2. 正则提取 window.__APOLLO_STATE__
        # 快手的数据通常包裹在 script 标签中
        pattern = r'window\.__APOLLO_STATE__\s*=\s*(\{.+?\});'
        match = re.search(pattern, html_content)
        
        if not match:
            print("错误：未能找到快手 Apollo 状态数据")
            return []

        # 3. 解析 JSON
        full_data = json.loads(match.group(1))
        
        # 4. 链路追踪 (对应 TS 的逻辑)
        # a. 找到 ROOT_QUERY 里的热榜引用 key
        root_query = full_data.get("defaultClient", {}).get("ROOT_QUERY", {})
        hot_rank_ref = root_query.get('visionHotRank({"page":"home"})')
        
        if not hot_rank_ref:
            print("错误：ROOT_QUERY 中未发现热榜指针")
            return []
        
        # b. 获取热榜列表数据的 ID (例如: "$ROOT_QUERY.visionHotRank...")
        hot_rank_id = hot_rank_ref.get("id")
        hot_rank_data = full_data.get("defaultClient", {}).get(hot_rank_id, {})
        
        # c. 遍历 items
        items = hot_rank_data.get("items", [])
        result = []
        
        client_store = full_data.get("defaultClient", {})
        
        for item_ref in items:
            item_id = item_ref.get("id")
            # 获取具体项的数据
            hot_item = client_store.get(item_id, {})
            
            # 过滤置顶项
            if hot_item.get("tagType") == "置顶":
                continue
                
            name = hot_item.get("name", "")
            # 提取 ID (去除前缀)
            clean_id = item_id.replace("VisionHotRankItem:", "")
            
            result.append({
                "id": clean_id,
                "title": name,
                "url": f"https://www.kuaishou.com/search/video?searchKey={quote(name)}",
                "extra": {
                    "icon": hot_item.get("iconUrl"),
                }
            })
            
        return result

    except Exception as e:
        print(f"获取快手热榜失败: {e}")
        return []
