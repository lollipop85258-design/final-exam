import gradio as gr
import ai_parser
import service


def handle_add_review(comment):
    try:
        ask = ai_parser.make_groq_ask()
    except Exception:
        return "AI 暫時無法回應，請稍後再試。", get_stats_table()
    result = service.add_review(comment, ask)
    return result["message"], get_stats_table()


def get_stats_table():
    rows = service.list_stats()
    return [[r["餐廳"], r["評論數"], r["平均評分"], r["正面評論數"]] for r in rows]


def build_demo():
    with gr.Blocks() as demo:
        gr.Markdown("# AI 校園餐廳評論分析")
        with gr.Tab("新增評論"):
            comment_input = gr.Textbox(
                label="評論內容",
                lines=3,
                placeholder="例如：二餐的咖哩飯很好吃，份量也很多",
            )
            submit_btn = gr.Button("送出評論")
            output_msg = gr.Textbox(label="系統訊息", interactive=False)
        with gr.Tab("餐廳統計"):
            refresh_btn = gr.Button("重新整理統計")
            stats_table = gr.Dataframe(
                headers=["餐廳", "評論數", "平均評分", "正面評論數"],
                value=get_stats_table,
                interactive=False,
            )
            refresh_btn.click(fn=get_stats_table, outputs=stats_table)
        submit_btn.click(
            fn=handle_add_review,
            inputs=comment_input,
            outputs=[output_msg, stats_table],
        )
    return demo


if __name__ == "__main__":
    build_demo().launch()
gr.Markdown("使用說明：請在「新增評論」輸入餐廳評價，並於「餐廳統計」查看各餐廳排行。")