# OpenAPI definition


**简介**:OpenAPI definition


**HOST**:http://192.168.1.100


**联系人**:


**Version**:v0


**接口路径**:/authority/v3/api-docs?group=default


[TOC]






# 版权信息设置 Web API


## 获取版权设置


**接口地址**:`/authority/copyright/get`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|ResultCopyrightResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 版权设置


**接口地址**:`/authority/copyright/set`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|copyrightSaveReq|CopyrightSaveReq|body|true|CopyrightSaveReq|CopyrightSaveReq|
|&emsp;&emsp;logoBase64|系统logo图片base64，当文件存在时会优先以文件为主||false|string||
|&emsp;&emsp;copyright|版权信息||false|string||
|&emsp;&emsp;systemMainTitle|系统主标题||false|string||
|&emsp;&emsp;systemSubTitle|系统副标题||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|Result|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 菜单资源


## 删除资源


**接口地址**:`/authority/resources/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 修改资源


**接口地址**:`/authority/resources/{id}/modify`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|resourceSaveReq|ResourceSaveReq|body|true|ResourceSaveReq|ResourceSaveReq|
|&emsp;&emsp;title|标题||true|string||
|&emsp;&emsp;path|路径||false|string||
|&emsp;&emsp;component|组件||false|string||
|&emsp;&emsp;global|公共菜单||false|boolean||
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;sequence|排序||false|integer(int32)||
|&emsp;&emsp;icon|菜单图标||false|string||
|&emsp;&emsp;parentId|父级菜单ID||true|integer(int64)||
|&emsp;&emsp;permission|资源编码||false|string||
|&emsp;&emsp;keepAlive|面是否开启缓存，开启后页面会缓存，不会重新加载，仅在标签页启用时有效||false|boolean||
|&emsp;&emsp;visible|是否可见||false|boolean||
|&emsp;&emsp;type|类型,可用值:directory,menu,iframe,link,button||false|string||
|&emsp;&emsp;description|描述||false|string||
|&emsp;&emsp;business|业务菜单||false|boolean||
|&emsp;&emsp;customDefine|自定义标记||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 按钮树形菜单


**接口地址**:`/authority/resources/button/tree`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>按钮树形菜单</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|customDefine|自定义|query|false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|TreeLong|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 添加资源


**接口地址**:`/authority/resources/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|resourceSaveReq|ResourceSaveReq|body|true|ResourceSaveReq|ResourceSaveReq|
|&emsp;&emsp;title|标题||true|string||
|&emsp;&emsp;path|路径||false|string||
|&emsp;&emsp;component|组件||false|string||
|&emsp;&emsp;global|公共菜单||false|boolean||
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;sequence|排序||false|integer(int32)||
|&emsp;&emsp;icon|菜单图标||false|string||
|&emsp;&emsp;parentId|父级菜单ID||true|integer(int64)||
|&emsp;&emsp;permission|资源编码||false|string||
|&emsp;&emsp;keepAlive|面是否开启缓存，开启后页面会缓存，不会重新加载，仅在标签页启用时有效||false|boolean||
|&emsp;&emsp;visible|是否可见||false|boolean||
|&emsp;&emsp;type|类型,可用值:directory,menu,iframe,link,button||false|string||
|&emsp;&emsp;description|描述||false|string||
|&emsp;&emsp;business|业务菜单||false|boolean||
|&emsp;&emsp;customDefine|自定义标记||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 资源列表 - [Levin] - [DONE]


**接口地址**:`/authority/resources/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|ResourcePageReq|ResourcePageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;parentId|父级ID||false|integer(int64)||
|&emsp;&emsp;type|类型,可用值:directory,menu,iframe,link,button||false|string||
|parentId|父ID|query|false|||
|type|类型|query|false|||
|name|名称|query|false|||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|IPageResourcePageResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 资源码


**接口地址**:`/authority/resources/permissions`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>只能看到自身资源码</p>



**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 菜单路由


**接口地址**:`/authority/resources/router`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>只能看到自身权限</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|status|是否启用|query|false|boolean||
|all|显示所有类型|query|false|boolean||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|TreeLong|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 操作日志


## 查询日志 - [DONE] - [Levin]


**接口地址**:`/authority/opt_logs`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询日志 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|OptLogPageReq|OptLogPageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;httpMethod|HTTP 请求方式||false|string||
|&emsp;&emsp;platform|请求平台||false|string||
|&emsp;&emsp;status|日志状态||false|boolean||
|&emsp;&emsp;description|操作行为||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|PageOptLog|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 查询日志 - [DONE] - [Levin]


**接口地址**:`/authority/opt_logs/{day}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询日志 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|day|天数|path|true|integer(int32)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 监听日志 - [DONE] - [Levin]


**接口地址**:`/authority/opt_logs/listener`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>监听日志 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|accessLogInfo|AccessLogInfo|body|true|AccessLogInfo|AccessLogInfo|
|&emsp;&emsp;tenantId|租户ID||false|integer(int64)||
|&emsp;&emsp;tenantCode|租户编码||false|string||
|&emsp;&emsp;ip|操作IP||false|string||
|&emsp;&emsp;location|地区信息||false|string||
|&emsp;&emsp;trace|日志链路追踪id日志标志||false|string||
|&emsp;&emsp;module|操作模块||false|string||
|&emsp;&emsp;description|操作描述||false|string||
|&emsp;&emsp;action|请求方法||false|string||
|&emsp;&emsp;uri|请求地址||false|string||
|&emsp;&emsp;httpMethod|HTTP Method||false|string||
|&emsp;&emsp;request|请求参数||false|string||
|&emsp;&emsp;response|返回值||false|string||
|&emsp;&emsp;message|异常描述||false|string||
|&emsp;&emsp;status|日志状态(true:正常;false:异常)||false|boolean||
|&emsp;&emsp;startTime|开始时间||false|string(date-time)||
|&emsp;&emsp;endTime|结束时间||false|string(date-time)||
|&emsp;&emsp;duration|消耗时间||false|integer(int64)||
|&emsp;&emsp;browser|浏览器信息||false|string||
|&emsp;&emsp;engine|浏览器引擎||false|string||
|&emsp;&emsp;os|操作系统||false|string||
|&emsp;&emsp;platform|平台||false|string||
|&emsp;&emsp;createdBy|创建者ID||false|integer(int64)||
|&emsp;&emsp;createdName|创建者名字||false|string||
|&emsp;&emsp;token|请求令牌||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 产品订阅


## 添加订阅


**接口地址**:`/authority/product_subscriptions`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>添加订阅</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|productSubscriptionSaveReq|ProductSubscriptionSaveReq|body|true|ProductSubscriptionSaveReq|ProductSubscriptionSaveReq|
|&emsp;&emsp;productId|产品ID||true|integer(int64)||
|&emsp;&emsp;tenantId|租户ID||true|integer(int64)||
|&emsp;&emsp;users|用户数量||true|integer(int32)||
|&emsp;&emsp;months|月数||true|integer(int32)||
|&emsp;&emsp;licensePrice|用户单价||false|number||
|&emsp;&emsp;totalAmount|总金额||false|number||
|&emsp;&emsp;discountAmount|优惠金额||false|number||
|&emsp;&emsp;statementPrice|结算单价||false|number||
|&emsp;&emsp;statementAmount|结算金额||false|number||
|&emsp;&emsp;startTime|开始时间||true|string(date-time)||
|&emsp;&emsp;endTime|结束时间||true|string(date-time)||
|&emsp;&emsp;paymentStatus|支付状态(0=待支付;10=部分支付;20=已支付)||false|string||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 编辑订阅


**接口地址**:`/authority/product_subscriptions/{id}`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>编辑订阅</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|productSubscriptionSaveReq|ProductSubscriptionSaveReq|body|true|ProductSubscriptionSaveReq|ProductSubscriptionSaveReq|
|&emsp;&emsp;productId|产品ID||true|integer(int64)||
|&emsp;&emsp;tenantId|租户ID||true|integer(int64)||
|&emsp;&emsp;users|用户数量||true|integer(int32)||
|&emsp;&emsp;months|月数||true|integer(int32)||
|&emsp;&emsp;licensePrice|用户单价||false|number||
|&emsp;&emsp;totalAmount|总金额||false|number||
|&emsp;&emsp;discountAmount|优惠金额||false|number||
|&emsp;&emsp;statementPrice|结算单价||false|number||
|&emsp;&emsp;statementAmount|结算金额||false|number||
|&emsp;&emsp;startTime|开始时间||true|string(date-time)||
|&emsp;&emsp;endTime|结束时间||true|string(date-time)||
|&emsp;&emsp;paymentStatus|支付状态(0=待支付;10=部分支付;20=已支付)||false|string||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 删除订阅


**接口地址**:`/authority/product_subscriptions/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>删除订阅</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 分页查询


**接口地址**:`/authority/product_subscriptions/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>分页查询</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|PageRequest|PageRequest|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|tenantId||query|true|integer(int64)||
|productId||query|true|integer(int64)||
|status||query|true|boolean||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|IPageProductSubscriptionPageResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 产品定义


## 添加产品


**接口地址**:`/authority/product-definitions`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>添加产品</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|productDefinitionSaveReq|ProductDefinitionSaveReq|body|true|ProductDefinitionSaveReq|ProductDefinitionSaveReq|
|&emsp;&emsp;name|产品名称||true|string||
|&emsp;&emsp;logo|产品Logo链接||false|string||
|&emsp;&emsp;description|产品描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 编辑产品


**接口地址**:`/authority/product-definitions/{id}`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>编辑产品</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|productDefinitionSaveReq|ProductDefinitionSaveReq|body|true|ProductDefinitionSaveReq|ProductDefinitionSaveReq|
|&emsp;&emsp;name|产品名称||true|string||
|&emsp;&emsp;logo|产品Logo链接||false|string||
|&emsp;&emsp;description|产品描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 删除产品


**接口地址**:`/authority/product-definitions/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>删除产品</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 编辑产品


**接口地址**:`/authority/product-definitions/{id}/permissions`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>编辑产品</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|RolePermissionResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 产品授权


**接口地址**:`/authority/product-definitions/{id}/permissions`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>产品授权</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|productDefPermissionReq|ProductDefPermissionReq|body|true|ProductDefPermissionReq|ProductDefPermissionReq|
|&emsp;&emsp;productId|产品定义ID||true|integer(int64)||
|&emsp;&emsp;resIdList|权限资源ID||true|array|integer(int64)|


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 产品列表


**接口地址**:`/authority/product-definitions/list`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>产品列表</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|name||query|true|string||
|status||query|true|boolean||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|DictObject|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 分页查询


**接口地址**:`/authority/product-definitions/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>分页查询</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|PageRequest|PageRequest|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|code||query|true|string||
|name||query|true|string||
|status||query|true|boolean||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|IPageProductDefinitionPageResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 地区管理


## 保存地址 - [DONE] - [Levin]


**接口地址**:`/authority/areas`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>保存地址 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|areaReq|AreaReq|body|true|AreaReq|AreaReq|
|&emsp;&emsp;id|ID||true|integer(int64)||
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;level|层级||false|integer(int32)||
|&emsp;&emsp;parentId|父级ID||true|integer(int64)||
|&emsp;&emsp;longitude|经度||false|number||
|&emsp;&emsp;latitude|纬度||false|number||
|&emsp;&emsp;sequence|排序||false|integer(int32)||
|&emsp;&emsp;source|数据来源||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 批量删除 - [DONE] - [Levin]


**接口地址**:`/authority/areas`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>批量删除 - [DONE] - [Levin]</p>



**请求示例**:


```javascript
[]
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|integers|integer|body|true|array||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 删除地址 - [DONE] - [Levin]


**接口地址**:`/authority/areas/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>删除地址 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id|国标码|path|true|integer(int32)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 查询子节点 - [DONE] - [Levin]


**接口地址**:`/authority/areas/{parent_id}/children`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询子节点 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|parent_id||path|true|integer(int32)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|AreaNodeResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 查询地址树


**接口地址**:`/authority/areas/trees`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询系统所有的组织树</p>



**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|TreeLong|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 登录日志


## 查询日志 - [DONE] - [Levin]


**接口地址**:`/authority/login_logs`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询日志 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|LoginLogPageReq|LoginLogPageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;principal|账号||false|string||
|&emsp;&emsp;nickName|名称||false|string||
|&emsp;&emsp;platform|请求平台||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|PageLoginLog|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 岗位管理


## 删除岗位


**接口地址**:`/authority/positions/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 编辑岗位


**接口地址**:`/authority/positions/{id}/modify`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|stationSaveReq|StationSaveReq|body|true|StationSaveReq|StationSaveReq|
|&emsp;&emsp;title|名称||true|string||
|&emsp;&emsp;code|职位编码||false|string||
|&emsp;&emsp;sequence|排序||false|integer(int32)||
|&emsp;&emsp;orgId|组织ID||true|integer(int64)||
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 添加岗位


**接口地址**:`/authority/positions/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|stationSaveReq|StationSaveReq|body|true|StationSaveReq|StationSaveReq|
|&emsp;&emsp;title|名称||true|string||
|&emsp;&emsp;code|职位编码||false|string||
|&emsp;&emsp;sequence|排序||false|integer(int32)||
|&emsp;&emsp;orgId|组织ID||true|integer(int64)||
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 岗位列表 - [Levin] - [DONE]


**接口地址**:`/authority/positions/list`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|orgId||query|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|PositionPageResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 分页查询 - [Levin] - [DONE]


**接口地址**:`/authority/positions/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|PositionPageReq|PositionPageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;title|名称||false|string||
|&emsp;&emsp;orgId|组织ID||false|integer(int64)||
|&emsp;&emsp;type|类型||false|integer(int32)||
|&emsp;&emsp;status|状态||false|boolean||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|IPagePositionPageResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 角色管理


## 编辑角色


**接口地址**:`/authority/roles/{id}`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|roleSaveReq|RoleSaveReq|body|true|RoleSaveReq|RoleSaveReq|
|&emsp;&emsp;id|id，如果外部传入为空，则自动生成||false|integer(int64)||
|&emsp;&emsp;name|角色名称||true|string||
|&emsp;&emsp;code|角色code，不传则自动生成||false|string||
|&emsp;&emsp;description|描述||false|string||
|&emsp;&emsp;status|状态||true|boolean||
|&emsp;&emsp;readonly|内置角色||false|boolean||
|&emsp;&emsp;scopeType|数据权限类型,可用值:50,40,30,20,10,0||true|integer(int32)||
|&emsp;&emsp;orgList|关联的组织id||false|array|integer(int64)|
|&emsp;&emsp;nameDuplicateCheck|是否校验重名||false|boolean||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 删除角色


**接口地址**:`/authority/roles/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 角色详情


**接口地址**:`/authority/roles/{id}/detail`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|RoleDetailResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 资源权限


**接口地址**:`/authority/roles/{role_id}/permissions`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>只能看到自身权限</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|role_id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|RolePermissionResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 分配资源


**接口地址**:`/authority/roles/{roleId}/assign-resources`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|roleId||path|true|integer(int64)||
|roleResSaveReq|RoleResSaveReq|body|true|RoleResSaveReq|RoleResSaveReq|
|&emsp;&emsp;resIdList|||true|array|integer(int64)|
|&emsp;&emsp;roleId|角色id||true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 分配用户


**接口地址**:`/authority/roles/{roleId}/assign-users`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|roleId||path|true|integer(int64)||
|roleUserSaveReq|RoleUserSaveReq|body|true|RoleUserSaveReq|RoleUserSaveReq|
|&emsp;&emsp;userIdList|用户ID||true|array|integer(int64)|
|&emsp;&emsp;roleId|角色id||true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 角色关联的资源


**接口地址**:`/authority/roles/{roleId}/role_res`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|roleId||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|RoleRes|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 角色关联的用户


**接口地址**:`/authority/roles/{roleId}/users`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|roleId||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|UserRoleResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 添加角色


**接口地址**:`/authority/roles/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|roleSaveReq|RoleSaveReq|body|true|RoleSaveReq|RoleSaveReq|
|&emsp;&emsp;id|id，如果外部传入为空，则自动生成||false|integer(int64)||
|&emsp;&emsp;name|角色名称||true|string||
|&emsp;&emsp;code|角色code，不传则自动生成||false|string||
|&emsp;&emsp;description|描述||false|string||
|&emsp;&emsp;status|状态||true|boolean||
|&emsp;&emsp;readonly|内置角色||false|boolean||
|&emsp;&emsp;scopeType|数据权限类型,可用值:50,40,30,20,10,0||true|integer(int32)||
|&emsp;&emsp;orgList|关联的组织id||false|array|integer(int64)|
|&emsp;&emsp;nameDuplicateCheck|是否校验重名||false|boolean||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 角色列表 - [Levin] - [DONE]


**接口地址**:`/authority/roles/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|RolePageReq|RolePageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;name|名称||false|string||
|&emsp;&emsp;status|是否禁用||false|boolean||
|&emsp;&emsp;scopeType|数据类型范围,可用值:50,40,30,20,10,0||false|integer(int32)||
|name|名称|query|false|||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|IPageRolePageResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 角色列表


**接口地址**:`/authority/roles/query_all`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|Role|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 平台管理


## 租户列表 - [Levin] - [DONE]


**接口地址**:`/authority/plat/site-setting`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|SiteSettingDetailResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 三方授权


## authorize


**接口地址**:`/authority/third-auth/{type}`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|type||path|true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|ThirdAuthResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## callback


**接口地址**:`/authority/third-auth/{type}/callback`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|type||path|true|string||
|callback||query|true|AuthCallback|AuthCallback|
|&emsp;&emsp;code|||false|string||
|&emsp;&emsp;auth_code|||false|string||
|&emsp;&emsp;state|||false|string||
|&emsp;&emsp;authorization_code|||false|string||
|&emsp;&emsp;oauth_token|||false|string||
|&emsp;&emsp;oauth_verifier|||false|string||
|&emsp;&emsp;user|||false|string||
|&emsp;&emsp;error|||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|LoginResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 微信小程序一键登录


**接口地址**:`/authority/third-auth/wechat-mini-program/one-click-login`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>通过code和phoneCode进行微信小程序一键登录</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|wechatMiniProgramLoginReq|WechatMiniProgramLoginReq|body|true|WechatMiniProgramLoginReq|WechatMiniProgramLoginReq|
|&emsp;&emsp;code|微信小程序登录code||true|string||
|&emsp;&emsp;phoneCode|微信小程序手机号授权code||false|string||
|&emsp;&emsp;clientId|客户端ID||true|string||
|&emsp;&emsp;clientSecret|客户端密钥||true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|LoginResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 数据源管理


## 删除数据源


**接口地址**:`/authority/db-setting/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 编辑数据源


**接口地址**:`/authority/db-setting/{id}/modify`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|dbSettingSaveReq|DbSettingSaveReq|body|true|DbSettingSaveReq|DbSettingSaveReq|
|&emsp;&emsp;name|连接名||true|string||
|&emsp;&emsp;dbType|数据库类型||true|string||
|&emsp;&emsp;username|用户名||true|string||
|&emsp;&emsp;password|密码||true|string||
|&emsp;&emsp;host|host||true|string||
|&emsp;&emsp;driverClassName|驱动类型||true|string||
|&emsp;&emsp;description|||false|string||
|&emsp;&emsp;locked|是否禁用||false|boolean||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## Ping数据库


**接口地址**:`/authority/db-setting/{id}/ping`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 查询可用


**接口地址**:`/authority/db-setting/active`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询可用数据源</p>



**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|DbSetting|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 添加数据源


**接口地址**:`/authority/db-setting/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|dbSettingSaveReq|DbSettingSaveReq|body|true|DbSettingSaveReq|DbSettingSaveReq|
|&emsp;&emsp;name|连接名||true|string||
|&emsp;&emsp;dbType|数据库类型||true|string||
|&emsp;&emsp;username|用户名||true|string||
|&emsp;&emsp;password|密码||true|string||
|&emsp;&emsp;host|host||true|string||
|&emsp;&emsp;driverClassName|驱动类型||true|string||
|&emsp;&emsp;description|||false|string||
|&emsp;&emsp;locked|是否禁用||false|boolean||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 分页查询


**接口地址**:`/authority/db-setting/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>分页查询</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|pageRequest||query|true|PageRequest|PageRequest|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|name||query|true|string||
|dbType||query|true|string||
|locked||query|true|boolean||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|PageDbSetting|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 微信登录管理


## 微信用户登录


**接口地址**:`/authority/wechat/login`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>微信用户登录</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|wechatLoginReq|WechatLoginReq|body|true|WechatLoginReq|WechatLoginReq|
|&emsp;&emsp;tenantCode|租户编码||true|string||
|&emsp;&emsp;userId|客户id||true|integer(int64)||
|&emsp;&emsp;userUid|客户uid||true|string||
|&emsp;&emsp;userName|客户名称||true|string||
|&emsp;&emsp;unionid|unionid||false|string||
|&emsp;&emsp;openid|openid||true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|WxLoginResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 系统字典


## 查询字典子项 - [DONE] - [Levin]


**接口地址**:`/authority/dict/{code}/list`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询字典子项</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|code|编码|path|true|string||
|Accept-Language|语言|header|false|||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|DictString|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 查询字典子项


**接口地址**:`/authority/dict/{dict_id}/items`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询字典子项 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|dict_id|字典ID|path|true|integer(int64)||
|req||query|true|DictionaryItemPageReq|DictionaryItemPageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;dictCode|字典编码||false|string||
|&emsp;&emsp;label|标签||false|string||
|&emsp;&emsp;status|状态||false|boolean||
|label|名称|query|false|||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|PageSysDictItem|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 添加字典子项


**接口地址**:`/authority/dict/{dict_id}/items`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>添加字典子项 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|dict_id|字典ID|path|true|integer(int64)||
|dictItemSaveReq|DictItemSaveReq|body|true|DictItemSaveReq|DictItemSaveReq|
|&emsp;&emsp;dictCode|字典编码||true|string||
|&emsp;&emsp;label|名称||true|string||
|&emsp;&emsp;value|值||true|string||
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 编辑字典子项 - [DONE] - [Levin]


**接口地址**:`/authority/dict/{dict_id}/items/{item_id}`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>编辑字典子项 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|dict_id|字典ID|path|true|integer(int64)||
|item_id||path|true|integer(int64)||
|dictItemSaveReq|DictItemSaveReq|body|true|DictItemSaveReq|DictItemSaveReq|
|&emsp;&emsp;dictCode|字典编码||true|string||
|&emsp;&emsp;label|名称||true|string||
|&emsp;&emsp;value|值||true|string||
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 删除字典子项 - [DONE] - [Levin]


**接口地址**:`/authority/dict/{dict_id}/items/{item_id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>删除字典子项 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|dict_id|字典ID|path|true|integer(int64)||
|item_id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 编辑字典 - [DONE] - [Levin]


**接口地址**:`/authority/dict/{id}`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>编辑字典 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|dictSaveReq|DictSaveReq|body|true|DictSaveReq|DictSaveReq|
|&emsp;&emsp;code|字典编码(字典编码唯一)||true|string||
|&emsp;&emsp;type|字典类型 0=平台字典;1=租户字典||true|integer(int32)||
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 删除字典 - [DONE] - [Levin]


**接口地址**:`/authority/dict/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>删除字典 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 新增字典 - [DONE] - [Levin]


**接口地址**:`/authority/dict/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>新增字典 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|dictSaveReq|DictSaveReq|body|true|DictSaveReq|DictSaveReq|
|&emsp;&emsp;code|字典编码(字典编码唯一)||true|string||
|&emsp;&emsp;type|字典类型 0=平台字典;1=租户字典||true|integer(int32)||
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 字典列表 - [DONE] - [Levin]


**接口地址**:`/authority/dict/list`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询字典列表 - [DONE] - [Levin]</p>



**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|SysDictResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 刷新字典 - [DONE] - [Levin]


**接口地址**:`/authority/dict/refresh`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>刷新字典缓存数据 - [DONE] - [Levin]</p>



**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 消息模板


## 删除模板


**接口地址**:`/authority/message-template/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 模板详情


**接口地址**:`/authority/message-template/{id}/detail`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|MessageTemplateDetailResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 编辑模板


**接口地址**:`/authority/message-template/{id}/modify`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|messageTemplateSaveReq|MessageTemplateSaveReq|body|true|MessageTemplateSaveReq|MessageTemplateSaveReq|
|&emsp;&emsp;code|模板编码||false|string||
|&emsp;&emsp;name|模板名称||false|string||
|&emsp;&emsp;type|类型||false|array|string|
|&emsp;&emsp;subject|消息标题（如邮件标题）||false|string||
|&emsp;&emsp;content|消息内容模板，支持占位符||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 添加模板


**接口地址**:`/authority/message-template/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|messageTemplateSaveReq|MessageTemplateSaveReq|body|true|MessageTemplateSaveReq|MessageTemplateSaveReq|
|&emsp;&emsp;code|模板编码||false|string||
|&emsp;&emsp;name|模板名称||false|string||
|&emsp;&emsp;type|类型||false|array|string|
|&emsp;&emsp;subject|消息标题（如邮件标题）||false|string||
|&emsp;&emsp;content|消息内容模板，支持占位符||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 分页查询


**接口地址**:`/authority/message-template/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|MessageTemplatePageReq|MessageTemplatePageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;name|模板名称||false|string||
|&emsp;&emsp;type|类型||false|string||
|&emsp;&emsp;subject|消息标题（如邮件标题）||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|IPageMessageTemplatePageResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 消息通道


## 渠道详情


**接口地址**:`/authority/message-channel/detail`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|type||query|true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|MessageChannelDetailResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 渠道设置


**接口地址**:`/authority/message-channel/setting`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|messageChannelSaveReq|MessageChannelSaveReq|body|true|MessageChannelSaveReq|MessageChannelSaveReq|
|&emsp;&emsp;id|ID||false|integer(int64)||
|&emsp;&emsp;title|标题||false|string||
|&emsp;&emsp;type|类型||false|string||
|&emsp;&emsp;status|状态(0=禁用;1=启用)||false|boolean||
|&emsp;&emsp;setting|设置||false|object||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 消息通知


## 删除消息


**接口地址**:`/authority/message-notify/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 批量删除


**接口地址**:`/authority/message-notify/batch_remove`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
[]
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|integers|integer|body|true|array||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 消息列表 - [全部]


**接口地址**:`/authority/message-notify/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|MessageNotifyPageReq|MessageNotifyPageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;keyword|关键字||false|string||
|&emsp;&emsp;type|消息类型||false|string||
|&emsp;&emsp;userId|用户ID||false|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|IPageMessageNotifyPageResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 消息通知


**接口地址**:`/authority/message-notify/publish`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|messageNotifyPublishReq|MessageNotifyPublishReq|body|true|MessageNotifyPublishReq|MessageNotifyPublishReq|
|&emsp;&emsp;templateId|模板ID||false|integer(int64)||
|&emsp;&emsp;subscriberType|类型||false|integer(int32)||
|&emsp;&emsp;subscriberIdList|订阅人||true|array|integer(int64)|
|&emsp;&emsp;variables|变量||false|object||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 消息列表 - [订阅]


**接口地址**:`/authority/message-notify/subscribe-list`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|MessageNotifyPageReq|MessageNotifyPageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;keyword|关键字||false|string||
|&emsp;&emsp;type|消息类型||false|string||
|&emsp;&emsp;userId|用户ID||false|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|IPageMessageNotifyPageResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 验证码


## 验证码 - [DONE] - [Levin]


**接口地址**:`/authority/captcha`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>验证码 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|key||query|false|string||
|width||query|false|integer(int32)||
|height||query|false|integer(int32)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|CaptchaResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 业务字典


## 删除字典子项 - [DONE] - [Levin]


**接口地址**:`/authority/tenant-dict-items/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>删除字典子项 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 编辑字典子项 - [DONE] - [Levin]


**接口地址**:`/authority/tenant-dict-items/{id}/modify`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>编辑字典子项 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|dictItemSaveReq|DictItemSaveReq|body|true|DictItemSaveReq|DictItemSaveReq|
|&emsp;&emsp;dictCode|字典编码||true|string||
|&emsp;&emsp;label|名称||true|string||
|&emsp;&emsp;value|值||true|string||
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 添加字典子项


**接口地址**:`/authority/tenant-dict-items/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>添加字典子项 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|dictItemSaveReq|DictItemSaveReq|body|true|DictItemSaveReq|DictItemSaveReq|
|&emsp;&emsp;dictCode|字典编码||true|string||
|&emsp;&emsp;label|名称||true|string||
|&emsp;&emsp;value|值||true|string||
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 查询字典子项


**接口地址**:`/authority/tenant-dict-items/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询字典子项 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|DictionaryItemPageReq|DictionaryItemPageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;dictCode|字典编码||false|string||
|&emsp;&emsp;label|标签||false|string||
|&emsp;&emsp;status|状态||false|boolean||
|label|名称|query|false|||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|PageTenantDictItem|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 查询字典子项 - [DONE] - [Levin]


**接口地址**:`/authority/tenant-dict/{code}/list`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询字典子项</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|code|编码|path|true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|DictString|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 删除字典 - [DONE] - [Levin]


**接口地址**:`/authority/tenant-dict/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>删除字典 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 编辑字典 - [DONE] - [Levin]


**接口地址**:`/authority/tenant-dict/{id}/modify`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>编辑字典 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|tenantDictSaveReq|TenantDictSaveReq|body|true|TenantDictSaveReq|TenantDictSaveReq|
|&emsp;&emsp;code|编码类型(一颗树仅仅有一个统一的编码)||true|string||
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 新增字典 - [DONE] - [Levin]


**接口地址**:`/authority/tenant-dict/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>新增字典 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|tenantDictSaveReq|TenantDictSaveReq|body|true|TenantDictSaveReq|TenantDictSaveReq|
|&emsp;&emsp;code|编码类型(一颗树仅仅有一个统一的编码)||true|string||
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 同步字典 - [DONE] - [Levin]


**接口地址**:`/authority/tenant-dict/incr-sync`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>同步平台字典到租户字典库中 - [DONE] - [Levin]</p>



**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 字典列表 - [DONE] - [Levin]


**接口地址**:`/authority/tenant-dict/list`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询字典列表 - [DONE] - [Levin]</p>



**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|TenantDictResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 刷新字典 - [DONE] - [Levin]


**接口地址**:`/authority/tenant-dict/refresh`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>刷新字典缓存数据 - [DONE] - [Levin]</p>



**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 用户管理


## 编辑用户


**接口地址**:`/authority/users/{id}`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|userUpdateReq|UserUpdateReq|body|true|UserUpdateReq|UserUpdateReq|
|&emsp;&emsp;nickName|姓名||true|string||
|&emsp;&emsp;orgId|组织ID||false|integer(int64)||
|&emsp;&emsp;positionId|岗位ID||false|integer(int64)||
|&emsp;&emsp;email|邮箱||false|string||
|&emsp;&emsp;mobile|手机||false|string||
|&emsp;&emsp;sex|性别,可用值:0,1,2||false|string||
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;avatar|头像||false|string||
|&emsp;&emsp;nation|民族||false|string||
|&emsp;&emsp;education|学历||false|string||
|&emsp;&emsp;positionStatus|职位状态||false|string||
|&emsp;&emsp;description|工作描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 删除用户


**接口地址**:`/authority/users/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 获取数据权限


**接口地址**:`/authority/users/{id}/data_permission`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 重置密码


**接口地址**:`/authority/users/{id}/reset_password`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>重置密码,并且将随机生成的密码通过邮箱/短信的形式发送</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## ID批量查询


**接口地址**:`/authority/users/batch_ids`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
[]
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|integers|integer|body|true|array||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 根据id查找用户


**接口地址**:`/authority/users/byid/{id}`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|UserResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 根据username查找用户


**接口地址**:`/authority/users/byUsername/{username}`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|username||path|true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|UserResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 添加用户


**接口地址**:`/authority/users/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|userSaveReq|UserSaveReq|body|true|UserSaveReq|UserSaveReq|
|&emsp;&emsp;id|id，如果外部传入为空，则自动生成||false|integer(int64)||
|&emsp;&emsp;username|账号||true|string||
|&emsp;&emsp;password|密码||true|string||
|&emsp;&emsp;nickName|姓名||true|string||
|&emsp;&emsp;orgId|组织ID||false|integer(int64)||
|&emsp;&emsp;positionId|岗位ID||false|integer(int64)||
|&emsp;&emsp;email|邮箱||false|string||
|&emsp;&emsp;mobile|手机||false|string||
|&emsp;&emsp;sex|性别,可用值:0,1,2||false|string||
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;avatar|头像||false|string||
|&emsp;&emsp;nation|民族||false|string||
|&emsp;&emsp;education|学历||false|string||
|&emsp;&emsp;positionStatus|职位状态||false|string||
|&emsp;&emsp;description|工作描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 检查用户是否存在


**接口地址**:`/authority/users/exists`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|username|用户名|query|true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 用户列表 - [Levin] - [DONE]


**接口地址**:`/authority/users/export`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|userPageReq|UserPageReq|body|true|UserPageReq|UserPageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;keyword|关键词||false|string||
|&emsp;&emsp;sex|性别,可用值:0,1,2||false|string||
|&emsp;&emsp;email|邮箱||false|string||
|&emsp;&emsp;orgId|组织ID||false|integer(int64)||
|&emsp;&emsp;mobile|手机号||false|string||
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;education|学历||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|UserResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## ID批量查询


**接口地址**:`/authority/users/ids`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
[]
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|integers|integer|body|true|array||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|UserResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 用户列表 - [Levin] - [DONE]


**接口地址**:`/authority/users/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|UserPageReq|UserPageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;keyword|关键词||false|string||
|&emsp;&emsp;sex|性别,可用值:0,1,2||false|string||
|&emsp;&emsp;email|邮箱||false|string||
|&emsp;&emsp;orgId|组织ID||false|integer(int64)||
|&emsp;&emsp;mobile|手机号||false|string||
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;education|学历||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|IPageUserResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 终端管理


## 应用列表 - [Levin] - [DONE]


**接口地址**:`/authority/registered-client`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|clientId|clientId|query|true|string||
|clientName|clientName|query|true|string||
|current|当前页|query|false|integer(int32)||
|size|条数|query|false|integer(int32)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|IPageRegisteredClientRefResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 保存应用


**接口地址**:`/authority/registered-client`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|registeredClientRefReq|RegisteredClientRefReq|body|true|RegisteredClientRefReq|RegisteredClientRefReq|
|&emsp;&emsp;clientName|客户端名称||false|string||
|&emsp;&emsp;clientId|客户端ID||false|string||
|&emsp;&emsp;clientIdIssuedAt|客户端ID生效时间||false|string(date-time)||
|&emsp;&emsp;clientSecret|客户端秘钥||false|string||
|&emsp;&emsp;clientSecretExpiresAt|秘钥失效时间||false|string(date-time)||
|&emsp;&emsp;grantTypes|授权类型||false|array|string|
|&emsp;&emsp;redirectUris|重定向地址||false|string||
|&emsp;&emsp;scopes|授权范围||false|array|string|
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;tokenSettings|令牌配置||false|TokenSettingsReq|TokenSettingsReq|
|&emsp;&emsp;&emsp;&emsp;accessTokenTimeToLive|accessToken 有效时长(2小时) ||false|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;refreshTokenTimeToLive|refreshToken 有效时长(7天)||false|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 修改应用


**接口地址**:`/authority/registered-client/{id}`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|registeredClientRefReq|RegisteredClientRefReq|body|true|RegisteredClientRefReq|RegisteredClientRefReq|
|&emsp;&emsp;clientName|客户端名称||false|string||
|&emsp;&emsp;clientId|客户端ID||false|string||
|&emsp;&emsp;clientIdIssuedAt|客户端ID生效时间||false|string(date-time)||
|&emsp;&emsp;clientSecret|客户端秘钥||false|string||
|&emsp;&emsp;clientSecretExpiresAt|秘钥失效时间||false|string(date-time)||
|&emsp;&emsp;grantTypes|授权类型||false|array|string|
|&emsp;&emsp;redirectUris|重定向地址||false|string||
|&emsp;&emsp;scopes|授权范围||false|array|string|
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;tokenSettings|令牌配置||false|TokenSettingsReq|TokenSettingsReq|
|&emsp;&emsp;&emsp;&emsp;accessTokenTimeToLive|accessToken 有效时长(2小时) ||false|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;refreshTokenTimeToLive|refreshToken 有效时长(7天)||false|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 删除应用


**接口地址**:`/authority/registered-client/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 租户管理


## 删除租户


**接口地址**:`/authority/tenants/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 加载初始数据


**接口地址**:`/authority/tenants/{id}/init_sql_script`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 编辑租户


**接口地址**:`/authority/tenants/{id}/modify`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|tenantSaveReq|TenantSaveReq|body|true|TenantSaveReq|TenantSaveReq|
|&emsp;&emsp;code|租户编码||true|string||
|&emsp;&emsp;name|租户名称||true|string||
|&emsp;&emsp;type|租户类型||false|integer(int32)||
|&emsp;&emsp;status|认证状态||true|boolean||
|&emsp;&emsp;alias|租户简称||false|string||
|&emsp;&emsp;logo|LOGO||false|string||
|&emsp;&emsp;email|||false|string||
|&emsp;&emsp;contactPerson|联系人||false|string||
|&emsp;&emsp;contactPhone|联系方式||false|string||
|&emsp;&emsp;industry|行业||false|string||
|&emsp;&emsp;provinceId|省||false|integer(int64)||
|&emsp;&emsp;cityId|市||false|integer(int64)||
|&emsp;&emsp;districtId|区||false|integer(int64)||
|&emsp;&emsp;address|地址||false|string||
|&emsp;&emsp;creditCode|统一信用代码||false|string||
|&emsp;&emsp;legalPersonName|法人||false|string||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 字典刷新


**接口地址**:`/authority/tenants/{id}/refresh-dict`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 配置租户


**接口地址**:`/authority/tenants/{id}/setting`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|TenantSettingResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 配置租户


**接口地址**:`/authority/tenants/{id}/setting`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|tenantSettingReq|TenantSettingReq|body|true|TenantSettingReq|TenantSettingReq|
|&emsp;&emsp;siteUrl|站点地址||false|string||
|&emsp;&emsp;siteTitle|站点标题||false|string||
|&emsp;&emsp;siteSubTitle|站点子标题||false|string||
|&emsp;&emsp;siteLogo|站点LOGO||false|string||
|&emsp;&emsp;dbId|DB-ID||false|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 添加租户


**接口地址**:`/authority/tenants/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|tenantSaveReq|TenantSaveReq|body|true|TenantSaveReq|TenantSaveReq|
|&emsp;&emsp;code|租户编码||true|string||
|&emsp;&emsp;name|租户名称||true|string||
|&emsp;&emsp;type|租户类型||false|integer(int32)||
|&emsp;&emsp;status|认证状态||true|boolean||
|&emsp;&emsp;alias|租户简称||false|string||
|&emsp;&emsp;logo|LOGO||false|string||
|&emsp;&emsp;email|||false|string||
|&emsp;&emsp;contactPerson|联系人||false|string||
|&emsp;&emsp;contactPhone|联系方式||false|string||
|&emsp;&emsp;industry|行业||false|string||
|&emsp;&emsp;provinceId|省||false|integer(int64)||
|&emsp;&emsp;cityId|市||false|integer(int64)||
|&emsp;&emsp;districtId|区||false|integer(int64)||
|&emsp;&emsp;address|地址||false|string||
|&emsp;&emsp;creditCode|统一信用代码||false|string||
|&emsp;&emsp;legalPersonName|法人||false|string||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 查询可用


**接口地址**:`/authority/tenants/databases/active`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询可用数据源</p>



**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|DbSettingPageResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 查询可用


**接口地址**:`/authority/tenants/ids`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>查询可用数据源</p>



**请求示例**:


```javascript
[]
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|integers|integer|body|true|array||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|Tenant|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 租户列表


**接口地址**:`/authority/tenants/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|TenantPageReq|TenantPageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;name|名称||false|string||
|&emsp;&emsp;code|编码||false|string||
|&emsp;&emsp;type|类型||false|integer(int32)||
|&emsp;&emsp;status|状态||false|integer(int32)||
|&emsp;&emsp;industry|行业||false|integer(int32)||
|&emsp;&emsp;provinceId|省||false|integer(int64)||
|&emsp;&emsp;cityId|市||false|integer(int64)||
|&emsp;&emsp;districtId|区||false|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|IPageTenantPageResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# 组织架构


## 删除组织架构


**接口地址**:`/authority/org/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 编辑组织架构


**接口地址**:`/authority/org/{id}/modify`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|orgSaveReq|OrgSaveReq|body|true|OrgSaveReq|OrgSaveReq|
|&emsp;&emsp;id|id，如果外部传入为空，则自动生成||false|integer(int64)||
|&emsp;&emsp;label|名称||true|string||
|&emsp;&emsp;alias|简称||false|string||
|&emsp;&emsp;tel|部门电话||false|string||
|&emsp;&emsp;parentId|父ID||false|integer(int64)||
|&emsp;&emsp;sequence|排序||false|integer(int32)||
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 根据id获取组织


**接口地址**:`/authority/org/byid/{id}`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|OrgResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 根据id获取组织


**接口地址**:`/authority/org/byuid/{id}`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|OrgResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 创建组织架构


**接口地址**:`/authority/org/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|orgSaveReq|OrgSaveReq|body|true|OrgSaveReq|OrgSaveReq|
|&emsp;&emsp;id|id，如果外部传入为空，则自动生成||false|integer(int64)||
|&emsp;&emsp;label|名称||true|string||
|&emsp;&emsp;alias|简称||false|string||
|&emsp;&emsp;tel|部门电话||false|string||
|&emsp;&emsp;parentId|父ID||false|integer(int64)||
|&emsp;&emsp;sequence|排序||false|integer(int32)||
|&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 创建组织架构附用户


**接口地址**:`/authority/org/create-with-user`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|orgWithUserSaveReq|OrgWithUserSaveReq|body|true|OrgWithUserSaveReq|OrgWithUserSaveReq|
|&emsp;&emsp;orgSaveReq|新组织||true|OrgSaveReq|OrgSaveReq|
|&emsp;&emsp;&emsp;&emsp;id|id，如果外部传入为空，则自动生成||false|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;label|名称||true|string||
|&emsp;&emsp;&emsp;&emsp;alias|简称||false|string||
|&emsp;&emsp;&emsp;&emsp;tel|部门电话||false|string||
|&emsp;&emsp;&emsp;&emsp;parentId|父ID||false|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;sequence|排序||false|integer(int32)||
|&emsp;&emsp;&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;&emsp;&emsp;description|描述||false|string||
|&emsp;&emsp;userSaveReq|新用户||true|UserSaveReq|UserSaveReq|
|&emsp;&emsp;&emsp;&emsp;id|id，如果外部传入为空，则自动生成||false|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;username|账号||true|string||
|&emsp;&emsp;&emsp;&emsp;password|密码||true|string||
|&emsp;&emsp;&emsp;&emsp;nickName|姓名||true|string||
|&emsp;&emsp;&emsp;&emsp;orgId|组织ID||false|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;positionId|岗位ID||false|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;email|邮箱||false|string||
|&emsp;&emsp;&emsp;&emsp;mobile|手机||false|string||
|&emsp;&emsp;&emsp;&emsp;sex|性别,可用值:0,1,2||false|string||
|&emsp;&emsp;&emsp;&emsp;status|状态||false|boolean||
|&emsp;&emsp;&emsp;&emsp;avatar|头像||false|string||
|&emsp;&emsp;&emsp;&emsp;nation|民族||false|string||
|&emsp;&emsp;&emsp;&emsp;education|学历||false|string||
|&emsp;&emsp;&emsp;&emsp;positionStatus|职位状态||false|string||
|&emsp;&emsp;&emsp;&emsp;description|工作描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 查询系统所有的组织树


**接口地址**:`/authority/org/trees`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询系统所有的组织树</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|name||query|false|string||
|status||query|false|boolean||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|TreeLong|


**响应参数**:


暂无


**响应示例**:
```javascript

```


# I18N国际化


## 查询国际化 - [DONE] - [Levin]


**接口地址**:`/authority/i18n`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>查询国际化 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|I18nPageReq|I18nPageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;code|||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|IPageI18nDataPageResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 新增国际化 - [DONE] - [Levin]


**接口地址**:`/authority/i18n`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>新增国际化 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|i18nDataSaveReq|I18nDataSaveReq|body|true|I18nDataSaveReq|I18nDataSaveReq|
|&emsp;&emsp;code|编码||false|string||
|&emsp;&emsp;remark|备注||false|string||
|&emsp;&emsp;languages|各国语言||false|array|LocaleLanguage|
|&emsp;&emsp;&emsp;&emsp;locale|语言||false|string||
|&emsp;&emsp;&emsp;&emsp;message|消息||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 编辑国际化 - [DONE] - [Levin]


**接口地址**:`/authority/i18n/{id}`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>编辑国际化 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|i18nDataSaveReq|I18nDataSaveReq|body|true|I18nDataSaveReq|I18nDataSaveReq|
|&emsp;&emsp;code|编码||false|string||
|&emsp;&emsp;remark|备注||false|string||
|&emsp;&emsp;languages|各国语言||false|array|LocaleLanguage|
|&emsp;&emsp;&emsp;&emsp;locale|语言||false|string||
|&emsp;&emsp;&emsp;&emsp;message|消息||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 删除国际化 - [DONE] - [Levin]


**接口地址**:`/authority/i18n/{id}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>删除国际化 - [DONE] - [Levin]</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


# o-auth-2-endpoint


## request


**接口地址**:`/authority/oauth2/*`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## request_1


**接口地址**:`/authority/oauth2/*`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## request_2


**接口地址**:`/authority/oauth2/*`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## request_3


**接口地址**:`/authority/oauth2/*`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## request_4


**接口地址**:`/authority/oauth2/*`


**请求方式**:`PATCH`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## request_6


**接口地址**:`/authority/oauth2/*`


**请求方式**:`OPTIONS`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## request_5


**接口地址**:`/authority/oauth2/*`


**请求方式**:`HEAD`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## checkToken


**接口地址**:`/authority/oauth2/check_token`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## checkToken_1


**接口地址**:`/authority/oauth2/check_token`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## checkToken_2


**接口地址**:`/authority/oauth2/check_token`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## checkToken_3


**接口地址**:`/authority/oauth2/check_token`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## checkToken_4


**接口地址**:`/authority/oauth2/check_token`


**请求方式**:`PATCH`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## checkToken_6


**接口地址**:`/authority/oauth2/check_token`


**请求方式**:`OPTIONS`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## checkToken_5


**接口地址**:`/authority/oauth2/check_token`


**请求方式**:`HEAD`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


# Token管理


## 强退用户


**接口地址**:`/authority/token/{token}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>强退在线用户</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|token|令牌|path|true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 信息修改


**接口地址**:`/authority/token/change_info`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|changeUserInfoReq|ChangeUserInfoReq|body|true|ChangeUserInfoReq|ChangeUserInfoReq|
|&emsp;&emsp;email|邮箱||true|string||
|&emsp;&emsp;nickName|昵称||true|string||
|&emsp;&emsp;mobile|手机号||true|string||
|&emsp;&emsp;birthday|生日||false|string(date)||
|&emsp;&emsp;description|描述||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 修改密码


**接口地址**:`/authority/token/change_password`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|changePasswordReq|ChangePasswordReq|body|true|ChangePasswordReq|ChangePasswordReq|
|&emsp;&emsp;currentPassword|旧密码||true|string||
|&emsp;&emsp;newPassword|新密码||true|string||
|&emsp;&emsp;confirmPassword|确认密码||true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 用户信息


**接口地址**:`/authority/token/func_permissions`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>获取用户信息</p>



**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 修改密码


**接口地址**:`/authority/token/ignore/change_password`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|ignoreChangePwdReq|IgnoreChangePwdReq|body|true|IgnoreChangePwdReq|IgnoreChangePwdReq|
|&emsp;&emsp;username|用户名||true|string||
|&emsp;&emsp;originalPassword|旧密码||true|string||
|&emsp;&emsp;password|密码||true|string||
|&emsp;&emsp;confirmPassword|确认密码||true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 用户登录


**接口地址**:`/authority/token/login`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>用户登录</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|loginReq|LoginReq|body|true|LoginReq|LoginReq|
|&emsp;&emsp;tenantCode|租户编码||true|string||
|&emsp;&emsp;username|用户名||true|string||
|&emsp;&emsp;password|密码||true|string||
|&emsp;&emsp;loginType|登录类型||true|string||
|&emsp;&emsp;vcCode|验证码||false|string||
|&emsp;&emsp;vcToken|验证码对应token||false|string||
|&emsp;&emsp;clientId|客户端ID||true|string||
|&emsp;&emsp;clientSecret|客户端密钥||true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|LoginResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 退出登录


**接口地址**:`/authority/token/logout`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 在线用户


**接口地址**:`/authority/token/online`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>分页查询在线用户列表</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|req||query|true|UserOnlinePageReq|UserOnlinePageReq|
|&emsp;&emsp;current|当前页码||false|integer(int64)||
|&emsp;&emsp;size|分页大小||false|integer(int64)||
|&emsp;&emsp;column|排序字段||false|string||
|&emsp;&emsp;asc|排序规则||false|boolean||
|&emsp;&emsp;tenantId|租户||false|integer(int64)||
|&emsp;&emsp;principal|账户名||false|string||
|&emsp;&emsp;platform|操作平台||false|string||
|&emsp;&emsp;clientId|客户端ID||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|IPageObject|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 获取密码策略


**接口地址**:`/authority/token/pwd/policy`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>获取密码策略</p>



**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|PasswordPolicyResp|


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 设置密码策略


**接口地址**:`/authority/token/pwd/policy`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>设置密码策略</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|passwordPolicyReq|PasswordPolicyReq|body|true|PasswordPolicyReq|PasswordPolicyReq|
|&emsp;&emsp;pwdStrength|密码强度,数字:NUMERIC 英文字母:ALPHABETIC 特殊字符：SPECIAL_CHAR||true|array|string|
|&emsp;&emsp;pwdMinLength|密码最小长度||true|integer(int32)||
|&emsp;&emsp;pwdReuseInterval|相同密码重复使用间隔，天||false|integer(int32)||
|&emsp;&emsp;pwdResetInterval|密码重置时间间隔，天||false|integer(int32)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 生成的随机密码


**接口地址**:`/authority/token/random-pwd`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>获取密码策略</p>



**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|ResultString|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data|返回数据|string||


**响应示例**:
```javascript
{
	"successful": true,
	"code": 0,
	"message": "",
	"timestamp": 0,
	"data": ""
}
```


## 重置密码


**接口地址**:`/authority/token/reset_password`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|resetPasswordReq|ResetPasswordReq|body|true|ResetPasswordReq|ResetPasswordReq|
|&emsp;&emsp;userId|用户id||true|integer(int64)||
|&emsp;&emsp;newPassword|密码||true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 用户信息


**接口地址**:`/authority/token/userinfo`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>获取用户信息</p>



**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|UserInfoDetails|


**响应参数**:


暂无


**响应示例**:
```javascript

```