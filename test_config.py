import config

def test_restaurants_list():
    expected = ["一餐", "二餐", "咖啡廳", "三餐", "麵包坊", "便利商店", "早餐店"]
    for r in expected:
        assert r in config.RESTAURANTS