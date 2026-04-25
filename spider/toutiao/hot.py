import requests

def fetch_toutiao_hot():
    """
    抓取今日头条热榜数据
    """
    # 1. 配置请求参数
    # origin=toutiao_pc 标识请求来自电脑端
    url = "https://www.toutiao.com/hot-event/hot-board/?origin=toutiao_pc"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "application/json, text/plain, */*",
        "Referer": "https://www.toutiao.com/"
    }

    try:
        # 2. 发起请求
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # 3. 解析 JSON 数据
        json_data = response.json()
        data_list = json_data.get("data", [])

        # 4. 数据映射 (对应 TS 的 map 操作)
        result = []
        for item in data_list:
            cluster_id = item.get("ClusterIdStr")
            # 处理可选链 LabelUri?.url
            label_uri = item.get("LabelUri")
            icon_url = label_uri.get("url") if label_uri else None

            result.append({
                "id": cluster_id,
                "title": item.get("title") or item.get("Title"), # 兼容大小写
                "url": f"https://www.toutiao.com/trending/{cluster_id}/",
                "extra": {
                    "icon": icon_url,
                }
            })
            
        return result

    except Exception as e:
        print(f"获取今日头条热榜失败: {e}")
        return []
