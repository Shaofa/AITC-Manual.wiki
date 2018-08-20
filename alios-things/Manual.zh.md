[EN](Manual.zh) | 中文

# AliOS Things 自测指南

* [AliOS Things 认证芯片类型](#chip)
  * [Wi-Fi SoC 类](#chip-wifi-soc)
  * [MCU 类](#chip-mcu)
  * [Bluetooth SoC 类](#chip-bluetooth-soc)
  * [2G/4G/NB-IoT SoC 类](#chip-2g-4g-nbiot-soc)

<a id="chip"></a>
## AliOS Things 认证芯片分类

<a id="chip-wifi-soc"></a>
### Wi-Fi SoC 类认证
<table>
  <tr>
    <th>等级</th>
    <th>测试项</th>
    <th>说明</th>
    <th>测试指南</th>
    <th>测试规范</th>
  </tr>
  <tr>
    <td rowspan="5">基础版</td>
    <td>AliOS Things Kernel 测试</td>
    <td>必测</td>
    <td><a href="Manual-API">Kernel 自测指南</a></td>
    <td><a href="Docs-API">Kernel 测试规范</a></td>
  </tr>
  <tr>
    <td>AliOS Things 通道测试</td>
    <td>必测</td>
    <td><a href="Manual-Channel">通道自测指南</a></td>
    <td><a href="Docs-Channel">通道测试规范</a></td>
  </tr>
  <tr>
    <td>AliOS Things 连接测试</td>
    <td>必测</td>
    <td><a href="Manual-Network">连接自测指南</a></td>
    <td><a href="Docs-Network">连接测试规范</a></td>
  </tr>
  <tr>
    <td>AliOS Things FOTA 测试</td>
    <td>必测</td>
    <td><a href="Manual-FOTA">FOTA 自测指南</a></td>
    <td><a href="Docs-FOTA">FOTA 测试规范</a></td>
  </tr>
  <tr>
    <td>AliOS Things 本地通信测试</td>
    <td>必测</td>
    <td><a href="Manual-Local">本地通信自测指</a></td>
    <td><a href="Docs-Local">本地通信测试规范</a></td>
  </tr>

  <tr>
    <td rowspan="1">高级版</td>
    <td>AliOS Things uMesh 测试</td>
    <td>必测</td>
    <td><a href="Manual-uMesh">uMesh 自测指南</a></td>
    <td><a href="Docs-uMesh">uMesh 测试规范</a></td>
  </tr>
  <tr>
    <td rowspan="1">专业版</td>
    <td>AliOS Things 安全测试</td>
    <td>必测</td>
    <td><a href="Manual-Security">安全自测指南</a></td>
    <td><a href="Docs-Security">安全测试规范</a></td>
  </tr>
  <tr>
  <tr>
</table>

<a id="chip-mcu"></a>
### MCU 类认证
<table>
  <tr>
    <th>等级</th>
    <th>测试项</th>
    <th>说明</th>
    <th>测试指南</th>
    <th>测试规范</th>
  </tr>
  <tr>
    <td rowspan="1">基础版</td>
    <td>AliOS Things Kernel 测试</td>
    <td>必测</td>
    <td><a href="Manual-API">Kernel 自测指南</a></td>
    <td><a href="Docs-API">Kernel 测试规范</a></td>
  </tr>
  <tr>
    <td rowspan="4">高级版</td>
    <td>AliOS Things 通道测试</td>
    <td>必测</td>
    <td><a href="Manual-Channel">通道自测指南</a></td>
    <td><a href="Docs-Channel">通道测试规范</a></td>
  </tr>
  <tr>
    <td>AliOS Things 连接测试</td>
    <td>必测</td>
    <td><a href="Manual-Network">连接自测指南</a></td>
    <td><a href="Docs-Network">连接测试规范</a></td>
  </tr>
  <tr>
    <td>AliOS Things FOTA 测试</td>
    <td>必测</td>
    <td><a href="Manual-FOTA">FOTA 自测指南</a></td>
    <td><a href="Docs-FOTA">FOTA 测试规范</a></td>
  </tr>
  <tr>
    <td>AliOS Things 本地通信测试</td>
    <td>必测</td>
    <td><a href="Manual-Local">本地通信自测指</a></td>
    <td><a href="Docs-Local">本地通信测试规范</a></td>
  </tr>
</table>

<a id="chip-bluetooth-soc"></a>
### Bluetooth SoC 类认证
<table>
  <tr>
    <th>等级</th>
    <th>测试项</th>
    <th>说明</th>
    <th>测试指南</th>
    <th>测试规范</th>
  </tr>
  <tr>
    <td rowspan="1">基础版</td>
    <td>AliOS Things Kernel 测试</td>
    <td>必测</td>
    <td><a href="Manual-API">Kernel 自测指南</a></td>
    <td><a href="Docs-API">Kernel 测试规范</a></td>
  </tr>
  <tr>
    <td rowspan="2">高级版</td>
    <td>AliOS Things 通道测试</td>
    <td>必测</td>
    <td><a href="Manual-Channel">通道自测指南</a></td>
    <td><a href="Docs-Channel">通道测试规范</a></td>
  </tr>
  <tr>
    <td>AliOS Things uMesh 测试</td>
    <td>选测</td>
    <td><a href="Manual-uMesh">uMesh 自测指南</a></td>
    <td><a href="Docs-uMesh">uMesh 测试规范</a></td>
  </tr>
  <tr>
    <td rowspan="1">安全版</td>
    <td>AliOS Things 安全测试</td>
    <td>必测</td>
    <td><a href="Manual-Security">安全自测指南</a></td>
    <td><a href="Docs-Security">安全测试规范</a></td>
  </tr>
</table>

<a id="chip-2g-4g-nbiot-soc"></a>
### 2G/4G/NB-IoT SoC 类认证
<table>
  <tr>
    <th>等级</th>
    <th>测试项</th>
    <th>说明</th>
    <th>测试指南</th>
    <th>测试规范</th>
  </tr>
  <tr>
    <td rowspan="2">基础版</td>
    <td>AliOS Things Kernel 测试</td>
    <td>必测</td>
    <td><a href="Manual-API">Kernel 自测指南</a></td>
    <td><a href="Docs-API">Kernel 测试规范</a></td>
  </tr>
  <tr>
    <td>AliOS Things 通道测试</td>
    <td>必测</td>
    <td><a href="Manual-Channel">通道自测指南</a></td>
    <td><a href="Docs-Channel">通道测试规范</a></td>
  </tr>
  <tr>
    <td rowspan="1">高级版</td>
    <td>AliOS Things FOTA 测试</td>
    <td>必测</td>
    <td><a href="Manual-FOTA">FOTA 自测指南</a></td>
    <td><a href="Docs-FOTA">FOTA 测试规范</a></td>
  </tr>
</table>