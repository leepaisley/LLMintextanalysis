import pandas as pd
import jieba
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sklearn.preprocessing import LabelEncoder
import numpy as np
from pathlib import Path

# 读取Excel文件
def read_excel(file_path, sheet_name=0, text_column='text', label_column='label'):
    df = pd.read_excel(file_path, sheet_name=sheet_name)
    if label_column in df.columns:
        df = df[[text_column, label_column]]
    else:
        df = df[[text_column]]
    # 确保文本列没有NaN值，并且转换为字符串类型
    df = df.dropna(subset=[text_column])
    df[text_column] = df[text_column].astype(str)
    return df

# 分词函数
def chinese_tokenizer(text):
    return jieba.cut(text)

# 创建模型管道
def create_model():
    return make_pipeline(TfidfVectorizer(tokenizer=chinese_tokenizer), MultinomialNB())

# 主函数
def main():
    file_path = Path("/Users/paisley/Documents/code/xy/data/data.xlsx")
    sheet_name = 0
    text_column = 'text'
    label_column = 'label'

    df = read_excel(file_path, sheet_name, text_column, label_column)

    if label_column in df.columns:
        df[label_column] = df[label_column].dropna().astype(str)
        label_encoder = LabelEncoder()
        encoded_labels = label_encoder.fit_transform(df[label_column])
        classes = label_encoder.classes_
    else:
        # 如果没有标签列，使用预定义的标签
        classes = ['电池续航', '流畅', '发热发烫']
        df[label_column] = np.nan  # 添加一个标签列，以便后续处理
        df[label_column] = df[label_column].astype(str)
        label_encoder = LabelEncoder()
        label_encoder.fit(classes)

    # 确保所有文本数据都是字符串类型，并且没有空字符串
    df[text_column] = df[text_column].apply(lambda x: str(x) if x else '-empty-')

    # 划分训练集和测试集
    X_train, X_test, y_train, y_test = train_test_split(df[text_column], encoded_labels, test_size=0.2, random_state=42)
    
    # 创建模型
    model = create_model()
    model.fit(X_train, y_train)
    predicted = model.predict(X_test)

    # 打印分类报告
    # print(classification_report(y_test, predicted, target_names=classes))

    # 对整个数据集进行预测
    predictions = model.predict(df[text_column])
    df['Predicted_Label'] = label_encoder.inverse_transform(predictions)

    # 保存结果
    output_path = file_path.parent / f"predicted_{file_path.name}"
    try:
        df.to_excel(str(output_path), index=False)
        print(f"Results saved to {output_path}")
    except PermissionError as e:
        print(f"Permission denied: unable to write to {output_path}. Error: {e}")
        print("Try saving the file to a different location or use a different filename.")

if __name__ == '__main__':
    main()