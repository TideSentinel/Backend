import requests

def fetch_tieba_hot():
    """
    抓取百度贴吧热议榜数据
    """
    # 1. 配置请求参数
    url = "https://tieba.baidu.com/hottopic/browse/topicList"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "application/json, text/plain, */*",
        "Referer": "https://tieba.baidu.com/"
    }

    try:
        # 2. 发起请求
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # 3. 解析 JSON 数据
        # 对应 TS 中的 res.data.bang_topic.topic_list
        json_data = response.json()
        topic_list = json_data.get("data", {}).get("bang_topic", {}).get("topic_list", [])

        # 4. 数据映射 (Mapping)
        result = []
        for item in topic_list:
            result.append({
                "id": item.get("topic_id"),
                "title": item.get("topic_name"),
                "url": item.get("topic_url")
            })
            
        return result

    except Exception as e:
        print(f"获取贴吧热议失败: {e}")
        return []
