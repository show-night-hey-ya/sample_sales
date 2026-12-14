import unittest  # Python標準のテスト用ライブラリ

from sales import total  # テスト対象の関数を読み込む


class TestTotal(unittest.TestCase):
    """total関数の単体テスト"""

    def test_multiple_sales(self):
        """複数件の金額が合計される"""
        sales = [{"金額": 1000}, {"金額": 2000}]
        # assertEqual(実際の値, 期待する値) で2つが等しいか確認する
        self.assertEqual(total(sales), 3000)

    def test_single_sale(self):
        """1件だけならその金額がそのまま返る"""
        self.assertEqual(total([{"金額": 500}]), 500)

    def test_empty_list(self):
        """空のリストなら0が返る"""
        # ループが1回も実行されず、resultの初期値0が返る
        self.assertEqual(total([]), 0)

    def test_negative_amount(self):
        """マイナスの金額は差し引かれる"""
        # 返品などでマイナスになる場合を想定
        sales = [{"金額": 1000}, {"金額": -300}]
        self.assertEqual(total(sales), 700)

    def test_missing_amount_key(self):
        """「金額」キーがないとKeyErrorになる"""
        # withブロックの中でKeyErrorが発生すればテスト成功
        with self.assertRaises(KeyError):
            total([{"価格": 1000}])


# このファイルを直接実行したときだけテストを開始する
if __name__ == "__main__":
    unittest.main()
