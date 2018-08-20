
# AliOS Things 认证
**AliOS Things认证**是由[阿里云IoT技术认证(Alibaba Cloud Technical  Certification，简称AITC)](https://github.com/AITC-LinkCertification/Link-Certification-Guide-Manual/wiki)提供，服务于使用AliOS Things的芯片供应商，用以确保AliOS Things稳定可靠的运行的在各类硬件平台上。为了给开发者提供一致的开发体验，AliOS Things认证对芯片功能、性能、稳定性和安全等提出统一的要求，满足这些要求即可获得阿里云IoT技术认证颁发的AliOS Things认证证书。

## 为什么做AliOS Things认证？
- 基于认证通过的芯片可以获得可靠且一致的开发体验，使开发人员能够专注于应用代码研发
- 认证通过的芯片可以保证稳定可靠地与阿里云连接和通信
- AliOS Things认证有助于弥合云开发人员和嵌入式工程师之间的差距，加速物联网硬件和软件生态的快速发展，使开发人员能够快速评估，原型化和产品化物联网解决方案。

## AliOS Things认证流程
* [Step1. 移植适配](#step1)
* [Step2. 认证申请](#step2)
* [Step3. 商家自测](#step3)
* [Step4. 样品邮寄](#step4)
* [Step5. 认证测试](#step5)
* [Step6. 颁发证书](#step6)

![](assets/process.png)

<a id="step1"></a>
### Step1. 移植适配
AliOS Things已经在GitHub开源并且提供完善的移植文档。详见 [https://github.com/alibaba/AliOS-Things.git](https://github.com/alibaba/AliOS-Things.git)

<a id="step2"></a>
### Step2. 认证申请
认证申请步骤如下：
1. 访问 [IoT认证支撑系统](https://certification.aliyun.com)，并服务申请
2. 产品类型选择 **芯片**
3. 根据实际通信类型选择 **Wi-Fi/BLE** 等，若认证MCU，通信类型选择 **无**
4. 根据芯片能力选择套餐类型 **AliOS Things认证-基础版/高级版/专业版**，套餐包含的测试项见套餐页面

>1. 申请认证服务前需要申请**企业用户**权限，申请企业用户权限时请务必准确并详细填写相关信息，以便快速通过审核
>2. 申请项目申请的详细信息，包括基本信息、产品信息和电子资料，为了提高认证效率，请确保所填信息及上传的资料的**完整性**和**准确性**
>3. 渠道推广信息中产品照片适用于商业展示，请提供芯片高清图片

<a id="step3"></a>
### Step3. 商家自测
项目提测后，提测者账号下在 **我的自测** 页面可以看到需要自测的用例，商家根据自测用例和[AliOS Things 自测指南](Manual.zh)进行自测。自测结果直接在线上系统里标注，当所有自测用例测试通过后，项目才会被审核通过，自测过程中有任何问题可以通过钉钉沟通。

<a id="step4"></a>
### Step4. 完善信息
资质审核通过且商家自测通过后，请查询[IoT认证支撑系统](https://certification.aliyun.com)首页，完善认证申请的详细信息，包括基本信息、软件信息、硬件信息和电子资料
> 为了避免认证申请被驳回，请确保所填信息及上传的资料的**完整性**和**准确性**

<a id="step4"></a>
### Step4. 样品邮寄 
样品邮寄内容包括但不限于：

|编号|项目|所需数量|说明|
|:---:|:---:|:---:|:---|
|1|开发板|3套|请在申请系统上传开发板驱动、使用手册等|
|2|电源|3套|若需要|
|3|串口线|3套|Micro USB/Mini USB/DB9 RS232|
|4|调试下载器|2套|若需要|
|5|通信模块|3套|若需要|
|6|天线|3套|若需要|
|7|通信卡|3套|若需要|
|8|其它配件|3套|若需要|

寄样前下载打印并完整填写[IoT技术认证样品邮寄清单](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E9%98%BF%E9%87%8C%E4%BA%91IoT%E6%8A%80%E6%9C%AF%E8%AE%A4%E8%AF%81%E6%A0%B7%E5%93%81%E9%82%AE%E5%AF%84%E6%B8%85%E5%8D%95.pdf)，随包裹一并寄出。邮寄地址如下：

```
邮寄地址：杭州市西湖区转塘河山路369号中大园区7号楼小邮局
联系电话：18557515801
收件人：少舒
```

> **注意：**
> 1. <a style="color:#ff0000">务必确保邮寄的硬件与自测的硬件相同</a>
> 2. <a style="color:#ff0000">为了避免二次邮寄，请务必一次性邮寄所有必需的硬件，邮寄前请通过钉钉或者电话确认</a>
> 3. <a style="color:#ff0000">若邮寄物中包含电池等易燃易爆物品，请务必提供相关合格证书或检验报告</a>
> 4. 为了提高效率，建议提前邮寄样品


*需要连云* 的芯片在寄样前请邮件申请测试激活码，并在送样前将激活码烧录至待送样设备中

```
邮件地址：linkcertification@list.alibaba-inc.com<br>
邮件主题：芯片认证测试设备申请-xxx公司
```

<a id="step5"></a>
### Step5. 认证测试
在商家自测全部通过并且收到设备后，阿里小二开始进行认证测试。认证期间会使用[阿里云云效系统](https://rdc.aliyun.com)作为缺陷管理系统，请提前注册阿里云账号。
> 为了提高认证效率，原则上认证周期不超过两个月，超期则判定为认证失败

<a id="step6"></a>
### Step6. 颁发证书
待所有认证测试项全部通过后，阿里云IoT会在[IoT认证测试服务平台](https://certification.aliyun.com)颁发线上阿里云IoT技术认证证书并邮件通知。
