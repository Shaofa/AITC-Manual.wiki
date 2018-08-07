# IoT技术认证指导手册

* [适用范围](#适用范围)
* [认证流程](#认证流程)
* [芯片认证寄样](#芯片认证寄样)
* [模组&设备认证寄样](#模组&设备认证寄样)
    * [Wi-Fi/BLE](#wi-fi/ble)
    * [2G/4G](#2g/4g)
    * [LoRa](#lora)
    * [NB-IoT](#nb-iot)
* [FAQ](#faq)

## 适用范围
本文为阿里云IoT芯片认证、模组认证和设备认证指导手册，适用于申请阿里云IoT技术认证的合作伙伴

## 认证流程
![](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E8%AE%A4%E8%AF%81%E6%B5%81%E7%A8%8B.png)
按照以上流程完成移植适配并自测后，登[IoT测试认证服务](https://certification.aliyun.com)申请认证服务。
> 1. 申请认证服务前需要申请**企业用户**权限，申请权限时请务必准确并详细填写相关信息，以便快速通过审核
> 2. 申请项目时请完整填写详细信息，以便快速通过项目审核

## 芯片认证寄样
点击查看 [详情](https://github.com/alibaba/AliOS-Things/wiki/Certification-Process.zh)

## 模组&设备认证寄样
* [Wi-Fi/BLE](#wi-fi/ble)
* [2G/4G](#2g/4g)
* [LoRa](#lora)
* [NB-IoT](#nb-iot)

### Wi-Fi/BLE
#### 软件测试
1. 寄样前请首先发送邮件申请认证激活码，并将申请拿到的激活码烧录至待邮寄的设备中。邮件格式如下：

    ```
    邮件地址：linkcertification@list.alibaba-inc.com 
    邮件主题：认证测试激活码申请-xxx公司
    ```
2. 软件测试对样品要求如下：

    |编号|项目|所需数量|说明|
    |:---:|:---:|:---:|:---|
    |1|开发板|4套|请在申请系统上传开发板驱动、使用手册等|
    |2|通信模块|4套|若需要|
    |3|天线|4套|若需要|
    |4|通信卡|4套|若需要|
    |5|串口线|4套|Micro USB/Mini USB/DB9 RS232|
    |6|下载器|2套|若需要|
    |7|其它配件|4套|若需要|
3. 邮寄样品前打印并填写[样品清单表](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E9%98%BF%E9%87%8C%E4%BA%91IoT%E6%8A%80%E6%9C%AF%E8%AE%A4%E8%AF%81%E6%A0%B7%E5%93%81%E9%82%AE%E5%AF%84%E6%B8%85%E5%8D%95.pdf)随样品一并邮寄，邮寄地址如下：
    ```
    收件姓名：璇枢
    收件地址：杭州市余杭区文一西路969号1号楼小邮局
    联系方式：15601890931
    ```
#### 硬件测试
1. 下载[硬件测试申请表](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E7%A1%AC%E4%BB%B6%E6%B5%8B%E8%AF%95%E7%94%B3%E8%AF%B7%E8%A1%A8/2G_4G_Wi-Fi%E9%80%9A%E7%94%A8-%E7%A1%AC%E4%BB%B6%E6%B5%8B%E8%AF%95%E7%94%B3%E8%AF%B7%E8%A1%A8-%E5%85%AC%E5%8F%B8-%E5%9E%8B%E5%8F%B7.docx)，完整填写后以邮件附件形式回复
2. 硬件测试对样品要求详见[硬件测试样机要求](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E6%A0%B7%E6%9C%BA%E8%A6%81%E6%B1%82/2G_4G_Wi-Fi_BLE%E7%A1%AC%E4%BB%B6%E6%B5%8B%E8%AF%95%E6%A0%B7%E6%9C%BA%E8%A6%81%E6%B1%82.pdf)
3. 硬件测试样品邮寄地址：
    ```
    收件姓名：李鹏
    收件单位：深圳信息通信研究院
    收件地址：广东省深圳市福田区深南大道1006号深圳国际创新中心G栋
    联系方式: 13554865211
    ```
4. 测试结果参考:<br>[测试记录模板](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/%E5%8D%97%E9%99%A2%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/Wi-Fi%E6%B5%8B%E8%AF%95%E8%AE%B0%E5%BD%95%E6%A8%A1%E7%89%88.xlsx)<br>[测试结果模板](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/%E5%8D%97%E9%99%A2%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/IoT%E6%8A%80%E6%9C%AF%E8%AE%A4%E8%AF%81%E6%B5%8B%E8%AF%95%E7%BB%93%E6%9E%9C%E6%A8%A1%E7%89%88-%E7%A1%AC%E4%BB%B6-Wi-Fi.pdf)

### 2G/4G
#### 软件测试
1. 软件测试对样品要求如下：

    |编号|项目|所需数量|说明|
    |:---:|:---:|:---:|:---|
    |1|开发板|4套|请在申请系统上传开发板驱动、使用手册等|
    |2|通信模块|4套|若需要|
    |3|天线|4套|若需要|
    |4|通信卡|4套|若需要|
    |5|串口线|4套|Micro USB/Mini USB/DB9 RS232|
    |6|下载器|2套|若需要|
    |7|其它配件|4套|若需要|
2. 邮寄样品前确保按照规范自测通过，填写自测报告并上传至认证测试服务
    > [2G软件测试规范](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E6%B5%8B%E8%AF%95%E8%A7%84%E8%8C%83/GPRS.zip)
    > [4G软件测试规范](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E6%B5%8B%E8%AF%95%E8%A7%84%E8%8C%83/4G.zip)
3. 邮寄样品前打印并填写[样品清单表](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E9%98%BF%E9%87%8C%E4%BA%91IoT%E6%8A%80%E6%9C%AF%E8%AE%A4%E8%AF%81%E6%A0%B7%E5%93%81%E9%82%AE%E5%AF%84%E6%B8%85%E5%8D%95.pdf)随样品一并邮寄，邮寄地址如下：
    ```
    收件姓名：少舒
    收件地址：杭州市西湖区转塘河山路369号中大园区7号楼小邮局
    联系方式：18557515801
    ```
#### 硬件测试
1. 下载[硬件测试申请表](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E7%A1%AC%E4%BB%B6%E6%B5%8B%E8%AF%95%E7%94%B3%E8%AF%B7%E8%A1%A8/2G_4G_Wi-Fi%E9%80%9A%E7%94%A8-%E7%A1%AC%E4%BB%B6%E6%B5%8B%E8%AF%95%E7%94%B3%E8%AF%B7%E8%A1%A8-%E5%85%AC%E5%8F%B8-%E5%9E%8B%E5%8F%B7.docx)，完整填写后以邮件附件形式回复
2. 硬件测试对样品要求详见[硬件测试样机要求](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E6%A0%B7%E6%9C%BA%E8%A6%81%E6%B1%82/2G_4G_Wi-Fi_BLE%E7%A1%AC%E4%BB%B6%E6%B5%8B%E8%AF%95%E6%A0%B7%E6%9C%BA%E8%A6%81%E6%B1%82.pdf)
3. 硬件测试样品邮寄地址：
    ```
    收件姓名：李鹏
    收件单位：深圳信息通信研究院
    收件地址：广东省深圳市福田区深南大道1006号深圳国际创新中心G栋
    联系方式：13554865211
    ```
4. 测试结果参考:<br>[GPRS测试记录模板](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/%E5%8D%97%E9%99%A2%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/GPRS%E6%B5%8B%E8%AF%95%E8%AE%B0%E5%BD%95%E6%A8%A1%E7%89%88.xlsx)<br>[GPRS测试结果模板](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/%E5%8D%97%E9%99%A2%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/IoT%E6%8A%80%E6%9C%AF%E8%AE%A4%E8%AF%81%E6%B5%8B%E8%AF%95%E7%BB%93%E6%9E%9C%E6%A8%A1%E7%89%88-%E7%A1%AC%E4%BB%B6-GPRS.pdf)<br>[LTE测试记录模板](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/%E5%8D%97%E9%99%A2%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/LTE%E6%B5%8B%E8%AF%95%E8%AE%B0%E5%BD%95%E6%A8%A1%E7%89%88.xlsx)<br>[LTE测试结果模板](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/%E5%8D%97%E9%99%A2%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/IoT%E6%8A%80%E6%9C%AF%E8%AE%A4%E8%AF%81%E6%B5%8B%E8%AF%95%E7%BB%93%E6%9E%9C%E6%A8%A1%E7%89%88-%E7%A1%AC%E4%BB%B6-LTE.pdf)

### LoRa
#### 软件测试
1. 若设备无法通过串口更改DevEUI等设备密钥，请寄样前先发送邮件申请2组设备密钥，并将申请拿到的密钥烧录至待邮寄的设备中。邮件格式如下：

    ```
    邮件地址：LinkWAN_Certification@list.alibaba-inc.com
    邮件主题：[认证密钥申请]xxx公司-xxx型号
    ```
2. 软件测试对样品要求如下：

    |编号|项目|所需数量|说明|
    |:---:|:---:|:---:|:---|
    |1|开发板|2套|请在申请系统上传开发板驱动、使用手册等|
    |2|通信模块|2套|请同开发板连接完成|
    |3|天线|2套|若需要|
    |4|串口线|2套|Micro USB/Mini USB/DB9 RS232|
    |5|其它配件|2套|若需要|
3. 邮寄样品前打印并填写[样品清单表](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E9%98%BF%E9%87%8C%E4%BA%91IoT%E6%8A%80%E6%9C%AF%E8%AE%A4%E8%AF%81%E6%A0%B7%E5%93%81%E9%82%AE%E5%AF%84%E6%B8%85%E5%8D%95.pdf)随样品一并邮寄，邮寄地址如下：
    ```
    收件姓名：布莫
    收件地址：杭州市西湖区转塘河山路369号中大园区7号楼小邮局 
    联系方式：18566262512
    ```
#### 硬件测试
1. 下载[硬件测试申请表](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E7%A1%AC%E4%BB%B6%E6%B5%8B%E8%AF%95%E7%94%B3%E8%AF%B7%E8%A1%A8/LoRa-%E7%A1%AC%E4%BB%B6%E6%B5%8B%E8%AF%95%E7%94%B3%E8%AF%B7%E8%A1%A8-%E5%85%AC%E5%8F%B8-%E5%9E%8B%E5%8F%B7%E8%A1%A8.docx)，完整填写后以邮件附件形式回复
2. 硬件测试对样品要求详见[硬件测试样机要求]()
3. 硬件测试样品邮寄地址：
    ```
    收件姓名：霍中杰
    收件单位：中国信息通信研究院
    收件地址：北京市海淀区学院路51号首享科技大厦三层
    联系方式：15201534102
    ```
4. 测试结果参考:<br>[测试记录模板](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/%E4%BF%A1%E9%80%9A%E9%99%A2%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/LoRa%E6%B5%8B%E8%AF%95%E8%AE%B0%E5%BD%95%E6%A8%A1%E6%9D%BF.xlsx)<br>[测试结果模板](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/%E4%BF%A1%E9%80%9A%E9%99%A2%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/IoT%E6%8A%80%E6%9C%AF%E8%AE%A4%E8%AF%81%E6%B5%8B%E8%AF%95%E7%BB%93%E6%9E%9C%E6%A8%A1%E6%9D%BF-%E7%A1%AC%E4%BB%B6-LoRa.pdf)<br>[综测仪MFG模式参考文件](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/%E4%BF%A1%E9%80%9A%E9%99%A2%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/RWC5020A_MFG_Test_Solution_RAN1850001-rev3(1).pdf)

### NB-IoT
#### 软件测试
1. 软件测试对样品要求如下：

    |编号|项目|所需数量|说明|
    |:---:|:---:|:---:|:---|
    |1|开发板|4套|请在申请系统上传开发板驱动、使用手册等|
    |2|通信模块|4套|若需要|
    |3|天线|4套|若需要|
    |4|通信卡|4套|若需要|
    |5|串口线|4套|Micro USB/Mini USB/DB9 RS232|
    |6|下载器|2套|若需要|
    |7|其它配件|4套|若需要|
2. 邮寄样品前确保按照[规范](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E6%B5%8B%E8%AF%95%E8%A7%84%E8%8C%83/NB-IoT.zip)自测通过，填写自测报告并上传至认证测试服务
3. 邮寄样品前打印并填写[样品清单表](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E9%98%BF%E9%87%8C%E4%BA%91IoT%E6%8A%80%E6%9C%AF%E8%AE%A4%E8%AF%81%E6%A0%B7%E5%93%81%E9%82%AE%E5%AF%84%E6%B8%85%E5%8D%95.pdf)随样品一并邮寄，邮寄地址如下：
    ```
    收件姓名：少舒
    收件地址：杭州市西湖区转塘河山路369号中大园区7号楼小邮局
    联系方式：18557515801
    ```
#### 硬件测试
1. 下载[硬件测试申请表](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E7%A1%AC%E4%BB%B6%E6%B5%8B%E8%AF%95%E7%94%B3%E8%AF%B7%E8%A1%A8/NB-IoT%E7%A1%AC%E4%BB%B6%E6%B5%8B%E8%AF%95%E7%94%B3%E8%AF%B7%E8%A1%A8-%E5%85%AC%E5%8F%B8-%E5%9E%8B%E5%8F%B7.docx)，完整填写后以邮件附件形式回复
2. 硬件测试对样品要求详见[硬件测试样机要求]()
3. 硬件测试样品邮寄地址：
    ```
    收件姓名：霍中杰
    收件单位：中国信息通信研究院
    收件地址：北京市海淀区学院路51号首享科技大厦三层
    联系方式：15201534102
    ```
4. 测试结果参考:<br>[测试记录模板](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/%E4%BF%A1%E9%80%9A%E9%99%A2%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/NB-IoT%E6%B5%8B%E8%AF%95%E8%AE%B0%E5%BD%95%E6%A8%A1%E6%9D%BF.xlsx)<br>[测试结果模板](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/%E4%BF%A1%E9%80%9A%E9%99%A2%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/IoT%E6%8A%80%E6%9C%AF%E8%AE%A4%E8%AF%81%E6%B5%8B%E8%AF%95%E7%BB%93%E6%9E%9C%E6%A8%A1%E6%9D%BF-%E7%A1%AC%E4%BB%B6-NB-IoT.pdf)

## FAQ