# 用户行为模式配置

# 行为模式权重（影响选择概率）
BEHAVIOR_WEIGHTS = {
    "quick_browse": 0.25,    # 快速浏览
    "deep_read": 0.20,       # 深度阅读
    "search_oriented": 0.25, # 搜索导向
    "social_browse": 0.20,   # 社交浏览
    "research_mode": 0.10    # 研究模式
}

# 各行为模式的详细参数
BEHAVIOR_PARAMS = {
    "quick_browse": {
        "page_load_time": (0.5, 1.5),
        "scroll_actions": (1, 2),
        "scroll_interval": (0.2, 0.8),
        "click_count": (0, 1),
        "stay_time": (1, 3),
        "final_stay": (1, 3),
        "click_again_prob": 0.1
    },
    "deep_read": {
        "page_load_time": (2, 4),
        "scroll_actions": (4, 8),
        "scroll_interval": (1, 3),
        "click_count": (2, 4),
        "stay_time": (5, 12),
        "final_stay": (4, 8),
        "click_again_prob": 0.4
    },
    "search_oriented": {
        "page_load_time": (1, 3),
        "scroll_actions": (2, 5),
        "scroll_interval": (0.5, 2),
        "click_count": (1, 3),
        "stay_time": (3, 8),
        "final_stay": (2, 6),
        "click_again_prob": 0.2
    },
    "social_browse": {
        "page_load_time": (1, 3),
        "scroll_actions": (2, 5),
        "scroll_interval": (0.5, 2),
        "click_count": (1, 2),
        "stay_time": (3, 8),
        "final_stay": (2, 6),
        "click_again_prob": 0.2
    },
    "research_mode": {
        "page_load_time": (1.5, 3.5),
        "scroll_actions": (3, 6),
        "scroll_interval": (0.8, 2.5),
        "click_count": (1, 3),
        "stay_time": (4, 10),
        "final_stay": (3, 6),
        "click_again_prob": 0.35
    }
}

# 资源加载概率
RESOURCE_LOAD_PROBS = {
    "css": 0.3,
    "js": 0.3,
    "image": 0.4
}

# 表单和搜索行为概率
INTERACTION_PROBS = {
    "form_fill": 0.2,
    "search": 0.15
}

# 图片悬停数量范围
IMAGE_HOVER_RANGE = {
    "deep_read": (2, 5),
    "default": (1, 3)
} 