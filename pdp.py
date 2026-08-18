import json
import hashlib
from config import *
from concurrent.futures import ThreadPoolExecutor
from scrapy import Selector
import os


import requests


import re
# import emoji


def c_replace(html=''):
    if isinstance(html, str):
        # print("🧹 Cleaning Data: Removing Unwanted Space and Character🧹")
        html = html.replace("&gt;", ">")
        html = html.replace("&lt;", "<")
        html = html.replace("&amp;", "&")
        html = html.replace("\r\n", " ")
        html = html.replace("", "")
        # html = html.replace(vbLf, " ").replace(vbCrLf, " ").replace(vbCr, " ")
        html = html.replace("\t", " ")
        html = html.replace("\n", " ")
        html = html.replace("\r", " ")
        html = html.replace(" ", " ")
        html = re.sub(r"<script[^>]>([\w\W]?)</script>", " ", html)
        html = re.sub(r"\* style specs start[^>]>([\w\W]?)style specs end *", " ", html)
        html = re.sub(r"<style[^>]>([\w\W]?)</style>", " ", html)
        html = re.sub(r"<!--([\w\W]*?)-->", " ", html)
        html = re.sub(r"<([\w\W]*?)>", " ", html)
        html = re.sub(r"<.*?>", " ", html)
        # html = str(emoji.get_emoji_regexp().sub(u'', html))
        html = re.sub(" +", " ", html)
        return html.strip()
cookies = {
    'anonymous_id': '73c0c8ea8d5e4e7b9edd27b35bf53418',
    'old_browser_anonymous_id': '73c0c8ea8d5e4e7b9edd27b35bf53418',
    '_pk_id.1.bb15': '51aa8f061d7fb8bb.1786096135.',
    'WZRK_G': 'd6971b44f1e54c08b8e260ed4cfb569c',
    'ajs_anonymous_id': '2bd178a0-0229-480f-b4fb-100bc67716a8',
    '_ga': 'GA1.1.1481444532.1786096137',
    '_fbp': 'fb.1.1786096139103.1581497194641326',
    'app_location_details': '%7B%22country%22%3A%22INDIA%22%2C%22city%22%3A%22MUMBAI%22%2C%22pincode%22%3A%22400070%22%7D',
    '_gcl_gs': '2.1.k1$i1786519679$u252575053',
    '_gcl_au': '1.1.1856568352.1786096134.235173232.1786611591.1786611707.244771197.1786611591.1786611707',
    '_ga_F1NJ1E2HJ2': 'GS2.1.s1786611545$o9$g1$t1786612172$j60$l0$h0',
    '_ga_ZW3KXXFEC0': 'GS2.1.s1786611548$o10$g1$t1786612179$j56$l0$h0',
    'WZRK_S_R99-84K-575Z': '%7B%22p%22%3A5%2C%22s%22%3A1786611545%2C%22t%22%3A1786612179%7D',
    '_pk_ref.1.bb15': '%5B%22%22%2C%22%22%2C1786612214%2C%22https%3A%2F%2Fwww.google.com%2F%22%5D',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'sec-ch-ua': '"Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36',
    # 'cookie': 'anonymous_id=73c0c8ea8d5e4e7b9edd27b35bf53418; old_browser_anonymous_id=73c0c8ea8d5e4e7b9edd27b35bf53418; _pk_id.1.bb15=51aa8f061d7fb8bb.1786096135.; WZRK_G=d6971b44f1e54c08b8e260ed4cfb569c; ajs_anonymous_id=2bd178a0-0229-480f-b4fb-100bc67716a8; _ga=GA1.1.1481444532.1786096137; _fbp=fb.1.1786096139103.1581497194641326; app_location_details=%7B%22country%22%3A%22INDIA%22%2C%22city%22%3A%22MUMBAI%22%2C%22pincode%22%3A%22400070%22%7D; _gcl_gs=2.1.k1$i1786519679$u252575053; _gcl_au=1.1.1856568352.1786096134.235173232.1786611591.1786611707.244771197.1786611591.1786611707; _ga_F1NJ1E2HJ2=GS2.1.s1786611545$o9$g1$t1786612172$j60$l0$h0; _ga_ZW3KXXFEC0=GS2.1.s1786611548$o10$g1$t1786612179$j56$l0$h0; WZRK_S_R99-84K-575Z=%7B%22p%22%3A5%2C%22s%22%3A1786611545%2C%22t%22%3A1786612179%7D; _pk_ref.1.bb15=%5B%22%22%2C%22%22%2C1786612214%2C%22https%3A%2F%2Fwww.google.com%2F%22%5D',
}

response = requests.get(
    'https://www.urbanladder.com/product/lewis-2-seater-fabric-sofa-in-lapis-blue-colour-9509382',
    cookies=cookies,
    headers=headers,
)

page_save_folder = fr'D:\html_pages\urbanladder_pdp'
os.makedirs(page_save_folder, exist_ok=True)
def process_data(data):
    pdp_url = data['url']
    _id = data['_id']
    unique_id = hashlib.md5(pdp_url.encode()).hexdigest()
    file_path = os.path.join(page_save_folder, f"{unique_id}.html")

    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

    else:
        response = requests.get(pdp_url, cookies=cookies, headers=headers)
        print("Response Status:", response.status_code)

        if response.status_code == 200:

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(response.text)
            print("Page fetched successfully")

        else:
            print("Failed to fetch page")
            return None

    selector = Selector(text=content)
    item ={}

    try:
        main_json = selector.xpath(
            '''//script[contains(text(),"window.APP_DATA = ")]//text()'''
        ).get()

        if not main_json:
            print("APP_DATA not found")
            return

        main_json = main_json.replace("window.APP_DATA = ", "").strip()

        # Convert JSON string → Python dictionary
        main_json = json.loads(main_json)

        print("APP_DATA JSON loaded successfully")

    except Exception as e:
        print("JSON error:", e)
        return
    try:
        product_name = main_json['reduxData']['catalog']['product_details']['name']
    except Exception as e:
        print(e)
    # reduxData.catalog.product_details.grouped_attributes[0].details
    # reduxData.catalog.product_details.grouped_attributes[6].title
    # try:
    #     Product_Highlights = main_json['reduxData']['catalog']['product_details']['grouped_attributes']['details']
    #     for i in Product_Highlights:
    #        label = i['label']
    #        value = i['value']
    #        item[label] = value
    # except Exception as e:
    #     print(e)

    # try:
    #     dimensions = main_json['props']['pageProps']['product']['dimensions']
    #     item = {}
    #     for i in dimensions:
    #        label = i['label']
    #         value = i['value']
    #
    #         item[label] = value
    # except Exception as e:
    #     print(e)

    # try:
    #     Properties = main_json['reduxData']['catalog']['product_details']['grouped_attributes']['details']
    #     for i in Properties:
    #        label = i['label']
    #        value = i['value']
    #        item[label] = value
    # except Exception as e:
    #     print(e)

    try:
        price_before_discount = main_json ['reduxData']['catalog']['product_meta']['price']['selling']['min']
    #     $.reduxData.catalog.product_meta.price.effective.max
    except Exception as e:
        print(e)

    try:
        price_after_discount = main_json ['reduxData']['catalog']['product_meta']['price']['effective']['max']

    except Exception as e:
        print(e)

    try:
        image = main_json['reduxData']['catalog']['product_details']['medias']
        image_list = '|'.join(
            [i['url'] for i in image if isinstance(i, dict) and i.get('url')]
        )

    except Exception as e:
        print("Image error:", e)
        image_list = ''
    Features = ''
    CareInstructions = ''
    Properties_list = []
    warranty = ''
    Returns = ''
    Qualitypromise = ''
    Product_highlight_list = []

    try:
        Care_Instructions = main_json['reduxData']['catalog']['product_details']['grouped_attributes']

        for c in Care_Instructions:

            title = c['title']

            if title == "Features":
                Features = c['details'][0]['value']
                Features = c_replace(Features)

            elif title == "Care Instructions":
                CareInstructions = c['details'][0]['value']


            elif title == "Properties":

                Properties = c['details']

                for p in Properties:
                    p_key = p['key']

                    p_value = p['value']

                    Properties_one = f'{p_key}:{p_value}'
                    Properties_list.append(Properties_one)



            elif title == "Warranty":
                warranty = c['details'][0]['value']
                warranty = c_replace(warranty)

            elif title == "Returns":
                Returns = c['details'][0]['value']
                Returns = c_replace(Returns)


            elif title == "Quality Promise":
                Qualitypromise = c['details'][0]['value']
                Qualitypromise = c_replace(Qualitypromise)


            elif title == "Product Highlights":

                Product_Highlights = c['details']

                for p in Product_Highlights:
                    p_key = p['key']

                    p_value = p['value']

                    Product_highlight_one = f'{p_key}:{p_value}'

                    Product_highlight_list.append(Product_highlight_one)

    except Exception as e:
        print("Grouped attributes error:", e)
    # try:
    #     Warranty = main_json['reduxData']['catalog']['product_details']['grouped_attributes']['details']
    #     for i in Warranty:
    #         label = i['label']
    #         value = i['value']
    #
    #         item[label] = value
    # except Exception as e:
    #     print(e)
    # try:
    #     Returns = main_json['reduxData']['catalog']['product_details']['grouped_attributes']['details']
    #     for i in Returns:
    #         label = i['label']
    #         value = i['value']
    #
    #         item[label] = value
    # except Exception as e:
    #     print(e)
    # try:
    #     Quality_Promise = main_json['reduxData']['catalog']['product_details']['grouped_attributes']['details']
    #     for i in Quality_Promise:
    #         label = i['label']
    #         value = i['value']
    #
    #         item[label] = value
    # except Exception as e:
    #     print(e)
    # try:
    #      product_description = main_json['reduxData']['theme']['theme']['config']['list[0]']['page[0]']['settings']
    #      for i in product_description:
    #          label = i['label']
    #          value = i['value']
    #
    #          item[label] = value
    # except Exception as e:
    #     print(e)
    item = {
        "_id": unique_id,
        "product_name": product_name,
        "price_before_discount": price_before_discount,
        "price_after_discount": price_after_discount,
        "image": image_list,
        "Properties": " | ".join(Properties_list),
        "Features": Features,
        "Quality_Promise": Qualitypromise,
        "Returns": Returns,
        "Warranty": warranty,
        "Care_Instructions": CareInstructions,
        "Product_Highlights": " | ".join(Product_highlight_list),
        "url": pdp_url
    }

    try:
        pdp_table.insert_one(item)
        print("Inserted !!!!!!!!!!!!!!!!")

        collection.update_one(
            {"_id": _id},
            {
                "$set": {
                    "status": "done"
                }
            }
        )

        print("Status updated to completed:", pdp_url)

    except Exception as e:
        print("MongoDB insert error:", e)

        collection.update_one(
            {"_id": _id},
            {
                "$set": {
                    "status": "error",
                    "error": str(e)
                }
            }
        )

# thread_limiter = Semaphore(MAX_THREADS)

if __name__ == "__main__":
    datas = collection.find({"status": "pending"})

    with ThreadPoolExecutor(max_workers=1) as executor:
        executor.map(process_data, datas)