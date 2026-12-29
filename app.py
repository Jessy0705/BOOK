"""介面層：Gradio 畫面。"""
import gradio as gr

import ai
import config
import service

service.init()
ask_ai = ai.get_ai()

with gr.Blocks(title="二手教科書") as demo:
    gr.Markdown("# 二手教科書刊登")
    gr.Markdown("使用說明：用一句話刊登二手教科書（寫出書名、書況和價格），也可以查詢未售出的書，或用刊登編號標記已售出。")

    with gr.Tab("刊登二手書"):
        description = gr.Textbox(label="刊登內容", placeholder="微積分課本八成新，賣 300 元", lines=3)
        publish_button = gr.Button("刊登", variant="primary")
        publish_result = gr.Textbox(label="結果", interactive=False)
        publish_button.click(lambda d: service.publish(d, ask_ai), description, publish_result)

    with gr.Tab("查詢"):
        category = gr.Dropdown([config.ALL] + config.CATEGORIES, value=config.ALL, label="科目類別")
        search_button = gr.Button("查詢", variant="primary")
        search_message = gr.Markdown()
        table = gr.Dataframe(headers=["編號", "書名", "類別", "書況", "價格"], interactive=False)
        search_button.click(service.search, category, [search_message, table])

    with gr.Tab("標記已售出"):
        book_id = gr.Textbox(label="刊登編號")
        sell_button = gr.Button("標記為已售出", variant="primary")
        sell_result = gr.Textbox(label="結果", interactive=False)
        sell_button.click(service.sell, book_id, sell_result)

if __name__ == "__main__":
    demo.launch()