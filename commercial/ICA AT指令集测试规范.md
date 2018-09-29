* [1. 适用范围](#1)
* [2. MQTT AT指令测试规范](#2)
    * [2.1 IMQTTMODE 指令测试](#2.1)
    * [2.2 IMQTTAUTH 指令测试](#2.2)
    * [2.3 IMQTTPARA 指令测试](#2.3)
    * [2.4 IMQTTCONN 指令测试](#2.4)
    * [2.5 IMQTTPUB 指令测试](#2.5)
    * [2.6 IMQTTSUB 指令测试](#2.6)
    * [2.7 IMQTTUNSUB 指令测试](#2.7)
    * [2.8 IMQTTRCVPUB 指令测试](#2.8)
    * [2.9 IMQTTSTATE/IMQTTDISCONN 指令测试](#2.9)
    * [2.10 支持TLS/非TLS通信(可选)](#2.10)
    * [2.11 支持QoS0/QoS1](#2.11)
    * [2.12 支持心跳](#2.12)
    * [2.13 支持session配置](#2.13)
    * [2.14 取消订阅](#2.14)
    * [2.15 断开连接](#2.15)
    * [2.16 大数据包支持](#2.16)
    * [2.17 反复建立连接](#2.17)
    * [2.18 反复认证、连接](#2.18)
* [3. CoAP AT指令测试规范](#3)
    * [3.1 ICOAPARA指令](#3.1)
    * [3.2 ICOAPAUTH指令测试](#3.2)
    * [3.3 ICOAPSENDREQ 指令测试](#3.3)
    * [3.4 大数据包支持](#3.4)
    * [3.5 反复认证、数据通信](#3.5)

<a id="1"></a>
## 1. 适用范围
本测试规范遵循[《ICA AT指令集规范 v0.4》](http://alios-things.oss-cn-shanghai.aliyuncs.com/Link%20Certification/%E6%B5%8B%E8%AF%95%E8%A7%84%E8%8C%83/ICA%E8%81%94%E7%9B%9FAT%E6%8C%87%E4%BB%A4%E9%9B%86%E8%A7%84%E8%8C%83%20v0.4.pdf)，以下测试用例只适用于遵循并实现了ICA AT指令集的模组。<br>

<a id="2"></a>
## 2. MQTT AT指令测试规

<a id="2.1"></a>
### 2.1 IMQTTMODE 指令测试
**用例编号**：WL-AT-MQTT-101<br>
**用例名称**：IMQTTMODE指令测试<br>
**测试目的**：验证模组IMQTTMODE指令<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.串口输入如下指令：<br>
AT+IMQTTMODE=0<br>
AT+IMQTTMODE?<br>
3.串口输入如下指令：<br>
AT+IMQTTMODE=2<br>
AT+IMQTTMODE?<br>
4.串口输入如下指令：<br>
AT+IMQTTMODE=3<br>
AT+IMQTTMODE?<br>
5.串口输入如下指令：<br>
AT+IMQTTMODE=1<br>
AT+IMQTTMODE?<br>
6.串口输入如下指令：<br>
AT+IMQTTMODE=a<br>
AT+IMQTTMODE?<br>
**预期结果**：<br>
1.步骤2，设置成功，读取到为mode0<br>
2.步骤3，设置失败，读取到为mode0<br>
3.步骤4，设置失败，读取到为mode0<br>
4.步骤5，设置成功，读取到为mode1<br>
5.步骤6，设置失败，读取到为mode1 <br>
**备注**：<br>

---
<a id="2.2"></a>
### 2.2 IMQTTAUTH 指令测试
**用例编号**：WL-AT-MQTT-102<br>
**用例名称**：IMQTTAUTH 指令测试<br>
**测试目的**：验证模组IMQTTAUTH指令<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.串口输入如下指令<br>
AT+IMQTTAUTH=”productkey”,”devicename”,”devicesecret”<br>
AT+IMQTTAUTH?<br>
3.串口输入如下指令：<br>
AT+IMQTTAUTH=”abc”,”def”,”xyz”<br>
AT+IMQTTAUTH?<br>
4.串口输入如下指令：<br>
AT+IMQTTAUTH= “productkey”,“devicename”<br>
AT+IMQTTAUTH?<br>
5.串口输入如下指令：<br>
AT+IMQTTAUTH=“productkey”<br>
AT+IMQTTAUTH?<br>
6.串口输入如下指令：<br>
AT+IMQTTAUTH=“productkey”，“devicename”，“devicesecret”，“abc”<br>
AT+IMQTTAUTH?<br>
**预期结果**：<br>
1.步骤2，执行成功，认证成功；读取到的key为productkey<br>
2.步骤3，执行成功，认证失败；读取到的key为abc<br>
3.步骤4，设置失败，读取到的key为abc<br>
4.步骤5，设置失败，读取到的key为abc<br>
5.步骤6，设置失败，读取到的key为abc<br>
**备注**：<br>

---
<a id="2.3"></a>
### 2.3 IMQTTPARA 指令测试
**用例编号**：WL-AT-MQTT-103<br>
**用例名称**：IMQTTPARA 指令测试<br>
**测试目的**：验证模组IMQTTPARA指令<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.分别通过串口输入x等于0，0.5, 1，5, 10，a，空<br>
AT+IMQTTPARA=“TIMEOUT”,x<br>
2.分别通过串口输入x等于0，1，10，a，空<br>
AT+IMQTTPARA=“CLEAN”,x<br>
3.分别通过串口输入x等于0，1，60，100，180，200，a，空<br>
AT+IMQTTPARA= “KEEPALIVE”,x<br>
4.分别通过串口输入x等于3.1，3.1.1，1.0，空<br>
AT+IMQTTVERSION=“VERSION”，x<br>
**预期结果**：<br>
1.步骤2，0.1、1、5执行返回成功，0、10、a、空 执行失败<br>
2.步骤3，0、1执行返回成功，10、a、空 执行失败<br>
3.步骤4，60、100、180执行返回成功，0、1、200、a、空执行失败<br>
4.步骤5，3.1、3.1.1执行成功，1.0、空 执行失败<br>
**备注**：<br>

---
<a id="2.4"></a>
### 2.4 IMQTTCONN 指令测试
**用例编号**：WL-AT-MQTT-104<br>
**用例名称**：IMQTTCONN 指令测试<br>
**测试目的**：验证模组IMQTTCONN指令<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.模组已通过AT输入IMQTTAUTH相应参数，并配置了IMQTTPARA参数<br>
3.通过串口输入：AT+IMQTTCONN<br>
4.模组清空参数，不做IMQTTAUTH，直接：AT+IMQTTCONN<br>
5.模组清空参数，做了AT+IMQTTAUTH，但是不设置IMQTTPARA，进行AT+IMQTTCONN<br>
**预期结果**：<br>
1.步骤3，返回成功<br>
2.步骤4，返回执行失败<br>
3.步骤5，返回执行失败<br>
**备注**：<br>

---
<a id="2.5"></a>
### 2.5 IMQTTPUB 指令测试
**用例编号**：WL-AT-MQTT-105<br>
**用例名称**：IMQTTPUB 指令测试<br>
**测试目的**：验证模组IMQTTPUB指令<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.模组已通过AT输入IMQTTAUTH相应参数，并配置了IMQTTPARA参数，执行了AT+IMQTTCONN连接成功<br>
3.通过串口输入如下指令：<br>
AT+IMQTTPUB=”/productkey/devicename/update”,0,”hello world”<br>
4.串口输入如下指令：<br>
AT+IMQTTPUB=”abc”,1,”hello world”<br>
5.串口输入如下指令：<br>
AT+IMQTTPUB=”abc”,4,”hello world”<br>
6.串口分别输入参数个数1，2，4个：<br>
如1个参数，则串口输入: AT+IMQTTPUB=“abc”<br>
**预期结果**：<br>
1.步骤3，返回成功<br>
2.步骤4，返回执行成功<br>
3.步骤5，返回执行失败<br>
4.步骤6，参数非3个的，都返回执行失败<br>
**备注**：<br>

---
<a id="2.6"></a>
### 2.6 IMQTTSUB 指令测试
**用例编号**：WL-AT-MQTT-106<br>
**用例名称**：IMQTTSUB 指令测试<br>
**测试目的**：验证模组IMQTTSUB指令<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.模组已通过AT输入IMQTTAUTH相应参数，并配置了IMQTTPARA参数，执行了AT+IMQTTCONN连接成功<br>
3.串口输入如下指令：<br>
AT+IMQTTSUB=”/productkey/devicename/get”,0<br>
4.串口输入如下指令：<br>
AT+IMQTTSUB=”abc”,1<br>
5.串口输入如下指令：<br>
AT+IMQTTPSUB=”abc”<br>
**预期结果**：<br>
1.步骤3，返回成功<br>
2.步骤4，返回执行失败<br>
3.步骤5，返回执行失败<br>
**备注**：<br>

---
<a id="2.7"></a>
### 2.7 IMQTTUNSUB 指令测试
**用例编号**：WL-AT-MQTT-107<br>
**用例名称**：IMQTTUNSUB 指令测试<br>
**测试目的**：验证模组IMQTTUNSUB指令<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.模组已通过AT输入IMQTTAUTH相应参数，并配置了IMQTTPARA参数，执行了AT+IMQTTCONN连接成功<br>
3.串口输入如下指令：<br>
AT+IMQTTSUB=”/productkey/devicename/get”,0<br>
4.串口输入如下指令：<br>
AT+IMQTTUNSUB=”/productkey/devicename/get”<br>
5.串口输入如下指令：<br>
AT+IMQTTPUNSUB=”abc”<br>
**预期结果**：<br>
1.步骤3，返回成功<br>
2.步骤4，返回成功<br>
3.步骤5，返回执行失败<br>
**备注**：<br>

---
<a id="2.8"></a>
### 2.8 IMQTTRCVPUB 指令测试
**用例编号**：WL-AT-MQTT-108<br>
**用例名称**：IMQTTRCVPUB指令测试<br>
**测试目的**：验证模组IMQTTRCVPUB指令<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.模组已通过AT输入IMQTTAUTH相应参数，并配置了IMQTTPARA参数，执行了AT+IMQTTCONN连接成功<br>
3.串口输入如下指令：<br>
AT+IMQTTSUB=”/productkey/devicename/get”,0<br>
4.从云端控制台，向/productkey/devicename/get publish消息<br>
**预期结果**：<br>
1.步骤3，返回成功<br>
2.步骤4，云端下发消息后，设备串口打印收到此消息内容<br>
**备注**：<br>

---
<a id="2.9"></a>
### 2.9 IMQTTSTATE/IMQTTDISCONN 指令测试
**用例编号**：WL-AT-MQTT-109<br>
**用例名称**：IMQTTSTATE/IMQTTDISCONN指令测试<br>
**测试目的**：验证模组IMQTTSTATE/IMQTTDISCONN指令<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.模组已通过AT输入IMQTTAUTH相应参数，并配置了IMQTTPARA参数，执行了AT+IMQTTCONN连接成功<br>
3.串口输入如下指令：<br>
AT+IMQTTSTATE?<br>
4.串口输入如下指令<br>
AT+IMQTTDISCONN<br>
5.串口输入如下指令：<br>
AT+IMQTTSTATE?<br>
**预期结果**：<br>
1.步骤3，返回状态1<br>
2.步骤4，返回成功<br>
3.步骤5，返回状态0 <br>
**备注**：<br>

---
<a id="2.10"></a>
### 2.10 支持TLS/非TLS通信(可选)
**用例编号**：WL-AT-MQTT-110<br>
**用例名称**：支持TLS/非TLS通信(可选)<br>
**测试目的**：验证模组可以通过TLS认证连接至阿里云<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.通过串口工具发送指令AT+IMQTTMODE=1（如不支持TLS，则此处为默认值）<br>
3.配置认证、连接参数，建立连接，pub消息<br>
4.设备订阅 /productkey/devicename/get <br>
5.服务端web控制台向/productkey/devicename/get发布消息<br>
6.串口发送AT+IMQTTMODE=0（如不支持TLS，则此处为默认值）<br>
7.重复步骤3~5<br>
**预期结果**：<br>
1.步骤2、3，每一步都设置成功，且模组pub消息，服务端收到此消息<br>
2.步骤5，服务端发布消息后，设备端收到<br>
3.步骤7，mode为0后，设备发布订阅可正常通信 <br>
**备注**：<br>

---
<a id="2.11"></a>
### 2.11 支持QoS0/QoS1
**用例编号**：WL-AT-MQTT-111<br>
**用例名称**：支持QoS0/QoS1<br>
**测试目的**：验证模组可以支持发布QoS0和QoS1消息<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.通过串口工具发送指令AT+IMQTTMODE=1（如不支持TLS，则此处为默认值）<br>
3.配置认证、连接参数，建立连接，pub QoS为1的消息<br>
4.再pub QoS为0的消息<br>
**预期结果**：<br>
1.步骤3，设备端可以发布qos=1的消息<br>
2.步骤4，设备端可以发布qos=0的消息<br>
**备注**：<br>

---
<a id="2.12"></a>
### 2.12 支持心跳
**用例编号**：WL-AT-MQTT-112<br>
**用例名称**：支持心跳<br>
**测试目的**：验证模组心跳机制生效<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.通过串口工具发送指令AT+IMQTTMODE=1（如不支持TLS，则此处为默认值）<br>
3.配置认证、连接参数，其中，keepalive字段，设置为90<br>
4.建立连接<br>
5.keepalive字段再设置为180，建立连接<br>
**预期结果**：<br>
1.步骤4，模组每隔90s发送ping request<br>
2.步骤5，模组每隔180s发送ping request<br>
**备注**：<br>

---
<a id="2.13"></a>
### 2.13 支持session配置
**用例编号**：WL-AT-MQTT-113<br>
**用例名称**：支持session配置<br>
**测试目的**：验证模组session配置生效<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.通过串口工具发送指令AT+IMQTTMODE=1（如不支持TLS，则此处为默认值）<br>
3.配置认证、连接参数，其中，clean session字段，设置为0，<br>
4.建立连接，设备订阅/productkey/devicename/get<br>
5.断开连接（使用AT+IMQTTDISCONN断开连接），服务端web控制台向/productkey/devicename/get发布消息<br>
6.建立连接，设备端可以收到服务端下发的缓存信息<br>
7.clean session字段再设置为1，重复步骤4、5、6 <br>
**预期结果**：<br>
1.步骤4、6，可成功建立连接<br>
2.步骤6，clean=0时，设备端可以收到云端的缓存信息<br>
3.步骤7，clean=1时，设备端不可以收到云端的缓存信息<br>
**备注**：<br>

---
<a id="2.14"></a>
### 2.14 取消订阅
**用例编号**：WL-AT-MQTT-114<br>
**用例名称**：取消订阅<br>
**测试目的**：验证模组取消订阅生效<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.通过串口工具发送指令AT+IMQTTMODE=1（如不支持TLS，则此处为默认值）<br>
3.配置认证、连接参数，建立连接<br>
4.模组sub /productkey/devicename/get<br>
5.服务端通过控制台向/productkey/devicename/get 发布消息<br>
6.模组AT+IMQTTUNSUB=”/productkey/devicename/get”<br>
7.服务端通过控制台向/productkey/devicename/get 发布消息<br>
**预期结果**：<br>
1.步骤5，模组收到服务端下发的消息<br>
2.步骤7，模组无法收到服务端下发的消息<br>
**备注**：<br>

---
<a id="2.15"></a>
### 2.15 断开连接
**用例编号**：WL-AT-MQTT-115<br>
**用例名称**：断开连接<br>
**测试目的**：验证模组断开连接生效<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.通过串口工具发送指令AT+IMQTTMODE=1（如不支持TLS，则此处为默认值）<br>
3.配置认证、连接参数，建立连接<br>
4.模组sub /productkey/devicename/get<br>
5.服务端通过控制台向/productkey/devicename/get 发布消息<br>
6.模组AT+IMQTTDISCONN<br>
7.服务端通过控制台向/productkey/devicename/get 发布消息<br>
8.模组pub消息<br>
**预期结果**：<br>
1.步骤5，模组收到服务端下发的消息<br>
2.步骤7，模组无法收到服务端下发的消息<br>
3.步骤8，模组无法pub出去消息<br>
**备注**：<br>

---
<a id="2.16"></a>
### 2.16 大数据包支持
**用例编号**：WL-AT-MQTT-116<br>
**用例名称**：大数据包支持<br>
**测试目的**：验证模组支持大数据包通信<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.通过串口工具发送指令AT+IMQTTMODE=1（如不支持TLS，则此处为默认值）<br>
3.配置认证、连接参数，建立连接<br>
4.模组sub /productkey/devicename/get<br>
5.服务端通过控制台向/productkey/devicename/get 发布消息，payload为512B~2KB大小<br>
6.模组pub /productkey/devicename/update，payload为512B大小<br>
**预期结果**：<br>
1.步骤5，模组收到服务端下发的消息，payload与从服务端下发的消息完全一致<br>
2.步骤6，服务端收到模组上报的消息，payload与从设备端上报的消息完全一致<br>
**备注**：<br>

---
<a id="2.17"></a>
### 2.17 反复建立连接
**用例编号**：WL-AT-MQTT-117<br>
**用例名称**：反复建立连接<br>
**测试目的**：验证模组反复建立连接不出现异常<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.通过串口工具发送指令AT+IMQTTMODE=1（如不支持TLS，则此处为默认值）<br>
3.配置认证、连接参数，其中clean session为0<br>
4.AT+IMQTTCONN<br>
5.AT+IMQTTDISCONN<br>
6.不断重复步骤4、5，重复100次，每秒循环一次<br>
**预期结果**：<br>
1.步骤5，100次不断建立连接时，设备不会出现死机、重启等异常，且无连接失败的情况<br>
**备注**：<br>

---
<a id="2.18"></a>
### 2.18 反复认证、连接
**用例编号**：WL-AT-MQTT-118<br>
**用例名称**：反复认证、连接<br>
**测试目的**：验证模组反复认证、连接不出现异常<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.通过串口工具发送指令AT+IMQTTMODE=1（如不支持TLS，则此处为默认值）<br>
3.配置认证、连接参数、建立连接<br>
4.不断重复步骤3，重复100次，每秒循环一次<br>
**预期结果**：<br>
1.步骤4，100次不断建立连接时，设备不会出现死机、重启等异常，且无认证、连接失败的情况<br>
**备注**：<br>

---
<a id="3"></a>
## 3. CoAP AT指令测试规范

<a id="3.1"></a>
### 3.1 ICOAPARA指令
**用例编号**：WL-AT-CoAP-201<br>
**用例名称**：ICOAPARA指令<br>
**测试目的**：验证模组ICOAPARA指令<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.分别通过串口输入如下内容：<br>
AT+ICOAPARA=“TIMEOUT”,1<br>
3.串口输入如下：<br>
AT+ICOAPARA=“TIMEOUT”,10<br>
4.串口输入如下：<br>
AT+ICOAPARA=“TIMEOUT”<br>
5.串口输入如下：<br>
AT+ICOAPARA=“ABC”,1<br>
**预期结果**：<br>
1.步骤2，设置成功，读取到timeout为1<br>
2.步骤3，设置失败<br>
3.步骤4，设置失败<br>
4.步骤5，设置失败<br>
**备注**：<br>

<a id="3.2"></a>
### 3.2 ICOAPAUTH指令测试
**用例编号**：WL-AT-CoAP-202<br>
**用例名称**：ICOAPAUTH指令测试<br>
**测试目的**：验证模组ICOAPAUTH指令<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.分别通过串口输入如下内容<br>
AT+ICOAPAUTH=“productkey”,“devicename”，“devicesecret”<br>
AT+ICOAPAUTH?<br>
3.串口输入如下：<br>
AT+ICOAPAUTH=“abc”,“def”，“xyz”<br>
AT+ICOAPAUTH?<br>
4.串口输入如下：<br>
AT+ICOAPAUTH= “productkey”,“devicename”<br>
AT+ICOAPAUTH?<br>
5.串口输入如下：<br>
AT+ICOAPAUTH=“productkey”<br>
AT+ICOAPAUTH?<br>
6.串口输入如下：<br>
AT+ICOAPAUTH=“productkey”，“devicename”，“devicesecret”，“abc”<br>
AT+IMQTTAUTH?<br>
**预期结果**：<br>
1.步骤2，执行成功，认证成功；读取到的key为productkey<br>
2.步骤3，执行成功，认证失败；读取到的key为abc<br>
3.步骤4，设置失败，读取到的key为abc<br>
4.步骤5，设置失败，读取到的key为abc<br>
5.步骤6，设置失败，读取到的key为abc<br>
**备注**：<br>

<a id="3.3"></a>
### 3.3 ICOAPSENDREQ 指令测试
**用例编号**：WL-AT-CoAP-203<br>
**用例名称**ICOAPSENDREQ 指令测试<br>
**测试目的**：验证模组 ICOAPSENDREQ 指令<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.模组已通过AT输入ICOAPAUTH相应参数<br>
3.通过串口输入<br>
AT+ICOAPSENDREQ=2,“/${productKey}.iot-as-coap.cn-shanghai.aliyuncs.com:5684/topic/${productkey}/${devicename}/update”,“hello world”<br>
4.串口输入<br>
AT+ICOAPSENDREQ=2,“abc”,“hello world”<br>
5.串口输入<br>
AT+ICOAPSENDREQ=2,“abc”<br>
**预期结果**：<br>
1.步骤3，返回成功<br>
2.步骤4，返回执行失败<br>
3.步骤5，返回执行失败<br>
**备注**：<br>

<a id="3.4"></a>
### 3.4 大数据包支持
**用例编号**：WL-AT-CoAP-204<br>
**用例名称**：大数据包支持<br>
**测试目的**：验证模组支持大数据包<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.模组已通过AT输入ICOAPAUTH相应参数<br>
3.串口输入：<br>
AT+ICOAPSENDREQ=2,“/${productKey}.iot-as-coap.cn-shanghai.aliyuncs.com:5684/topic/${productkey}/${devicename}/update”,“$payload”（其中payload为256B大小）<br>
**预期结果**：<br>
1.步骤5，模组收到服务端下发的消息，payload与从服务端下发的消息完全一致<br>
2.步骤6，服务端收到模组上报的消息，payload与从设备端上报的消息完全一致<br>
**备注**：<br>

<a id="3.5"></a>
### 3.5 反复认证、数据通信
**用例编号**：WL-AT-CoAP-205<br>
**用例名称**：反复认证、数据通信<br>
**测试目的**：验证模组反复认证、数据通信不出现异常<br>
**测试步骤**：<br>
1.模组处于开放环境，模组上电<br>
2.串口输入：<br>
AT+ICOAPAUTH=“productkey”,“devicename”，“devicesecret”<br>
3.串口输入：<br>
AT+ICOAPSENDREQ=2,”/${productKey}.iot-as-coap.cn-shanghai.aliyuncs.com:5684/topic/${productkey}/${devicename}/update”,“hello world”<br>
4.不断重复步骤2，重复100次，每秒循环一次<br>
**预期结果**：<br>
1.步骤4，100次不断建立连接时，设备不会出现死机、重启等异常，且无认证、连接失败的情况<br>
**备注**：<br>