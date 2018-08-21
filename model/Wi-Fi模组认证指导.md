## 认证规范

|编号|规范|备注|
|--|--|--|
|1|[软件测试规范](Wi-Fi模组自测规范)|d|
|2|[硬件测试规范](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/%E5%8D%97%E9%99%A2%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/IoT%E6%8A%80%E6%9C%AF%E8%AE%A4%E8%AF%81%E6%B5%8B%E8%AF%95%E7%BB%93%E6%9E%9C%E6%A8%A1%E7%89%88-%E7%A1%AC%E4%BB%B6-Wi-Fi.pd)|[测试记录参考表](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/%E5%8D%97%E9%99%A2%E8%87%AA%E6%B5%8B%E7%9B%B8%E5%85%B3/Wi-Fi%E6%B5%8B%E8%AF%95%E8%AE%B0%E5%BD%95%E6%A8%A1%E7%89%88.xlsx)|

## 认证流程
* [Step1. 移植适配](#step1)
* [Step2. 认证申请](#step2)
* [Step3. 商家自测](#step3)
* [Step4. 样品邮寄](#step4)
* [Step5. 认证测试](#step5)
* [Step6. 颁发证书](#step6)

![](assets/process.png)

<a id="step1"></a>
### Step1.  移植适配
- 若模组基于AliOS Things已认证芯片，请向芯片原厂申请移植适配支持
- 若模组基于Link SDK，请向阿里云IoT申请移植适配支持

<a id="step2"></a>
### Step2. 认证申请
认证申请步骤如下：
1. 访问 [IoT认证支撑系统](https://certification.aliyun.com)，并申请认证
2. 产品类型选择 **模组**
3. 通信类型选择 **Wi-Fi**
4. 技术方案根据实际情况选择 **基于AliOS Things/基于Link SDK/自有方案**
4. 套餐类型选择 **商业选型**，套餐包含的测试项见套餐页面

>1. 申请认证服务前需要申请**企业用户**权限，申请企业用户权限时请务必准确并详细填写相关信息，以便快速通过审核
>2. 申请项目申请的详细信息，包括基本信息、产品信息和电子资料，为了提高认证效率，请确保所填信息及上传的资料的**完整性**和**准确性**
>3. 渠道推广信息中产品照片适用于商业展示，请提供芯片高清图片

<a id="step3"></a>
### Step3. 商家自测
项目提测后，提测者账号下在 **我的自测** 页面可以看到需要自测的用例，商家根据自测用例和[Wi-Fi模组自测规范](Wi-Fi模组自测规范)进行自测。自测结果直接在线上系统里标注，当所有自测用例测试通过后，项目才会被审核通过，自测过程中有任何问题可以通过钉钉沟通。自测通过后需发送邮件申请认证激活码，并将申请拿到的激活码烧录至待邮寄的设备中。邮件格式如下：
```
邮件地址：linkcertification@list.alibaba-inc.com 
邮件主题：模组认证测试激活码申请-xxx公司
```

<a id="step4"></a>
### Step4. 样品邮寄 

#### 软件测试寄样
|编号|项目|所需数量|说明|
|:---:|:---:|:---:|:---|
|1|开发板|4套|请在申请系统上传开发板驱动、使用手册等|
|2|电源|4套|若需要|
|3|天线|4套|若需要|
|4|串口线|4套|Micro USB/Mini USB/DB9 RS232|
|5|调试下载器|2套|若需要|
|6|其它配件|4套|若需要|

寄样前下载打印并完整填写[IoT技术认证样品邮寄清单](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E9%98%BF%E9%87%8C%E4%BA%91IoT%E6%8A%80%E6%9C%AF%E8%AE%A4%E8%AF%81%E6%A0%B7%E5%93%81%E9%82%AE%E5%AF%84%E6%B8%85%E5%8D%95.pdf)，随包裹一并寄出。
邮寄地址如下：

```
收件姓名：璇枢
收件地址：杭州市余杭区文一西路969号1号楼小邮局
联系方式：15601890931
```

#### 硬件测试寄样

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

> **注意：**
> 1. <a style="color:#ff0000">务必确保邮寄的硬件与自测的硬件相同</a>
> 2. <a style="color:#ff0000">为了避免二次邮寄，请务必一次性邮寄所有必需的硬件，邮寄前请通过钉钉或者电话确认</a>
> 3. <a style="color:#ff0000">若邮寄物中包含电池等易燃易爆物品，请务必提供相关合格证书或检验报告</a>
> 4. 为了提高效率，建议提前邮寄样品

<a id="step5"></a>
### Step5. 认证测试
在商家自测全部通过并且收到设备后，阿里小二开始进行认证测试。认证期间会使用[阿里云云效系统](https://rdc.aliyun.com)作为缺陷管理系统，请提前注册阿里云账号。
> 为了提高认证效率，原则上认证周期不超过两个月，超期则判定为认证失败

<a id="step6"></a>
### Step6. 颁发证书
待所有认证测试项全部通过后，阿里云IoT会在[IoT认证测试服务平台](https://certification.aliyun.com)颁发线上的阿里云IoT技术认证证书并邮件通知。
