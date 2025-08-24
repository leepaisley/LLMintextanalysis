import pandas as pd
from openai import OpenAI


client = OpenAI(
    api_key="sk-FzG6mZFs2mGmgkYfWvfskuu7TYREEVqrD0WPmLShSYFhYkZw",
    base_url="https://api.moonshot.cn/v1",
)
 
# read excel
def read_excel(file_path):
    df = pd.read_excel(file_path)
    return df


def ask(prompt):
    response = client.chat.completions.create(
        model="moonshot-v1-32k",
        messages=[
            {
                "role": "user", 
                "content": "接下来这句话是一位用户关于产品的评论。请注意用户在评论时往往会采用比喻，暗讽和反诘的手段。请注意区分。"+
                           "这些隐含的评论往往含有一些类似表达，比如：形容等待时间，卡顿，加载情况等。"
                           "如果这个评论里面表达的对流畅度的赞同，请返回仅两个字：'流畅'。"+
                           "如果这个评论里面表达的对流畅度的否定，请返回仅三个字：'不流畅'。"+
                           "除此之外，请返回仅一个字：'无'。这里是用户评论："+prompt}
        ],
        temperature=0.3,
    )
    print(response.choices[0].message.content)
    return response.choices[0].message.content

# check
def process_excel(df, column_name):
    key_info_list = []
    for index, row in df.iterrows():
        text = row[column_name]
        key_info = ask(text)
        key_info_list.append(key_info)
    # # add key infomation to the "key_info column"
    df['key_info'] = key_info_list
    return df

# save
def save_to_excel(df, output_file):
    df.to_excel(output_file, index=False)

# main
def main():
    input_file = '/home/archer/test/xy/data/data.xlsx'  
    output_file = '/home/archer/test/xy/data/predict.xlsx'  
    column_name = 'text'  

    # read excel
    df = read_excel(input_file)

    # extract
    df = process_excel(df, column_name)

    # save excel
    save_to_excel(df, output_file)
    print(f"key info saved {output_file}")

if __name__ == "__main__":
    main()
