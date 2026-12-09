# OpenAPI definition


**简介**:OpenAPI definition


**HOST**:http://192.168.1.100:9100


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data|返回数据|CopyrightResp|CopyrightResp|
|&emsp;&emsp;logo|系统logo图片|string||
|&emsp;&emsp;copyright|版权信息|string||
|&emsp;&emsp;systemMainTitle|系统主标题|string||
|&emsp;&emsp;systemSubTitle|系统副标题|string||


**响应示例**:
```javascript
{
	"successful": true,
	"code": 0,
	"message": "",
	"timestamp": 0,
	"data": {
		"logo": "",
		"copyright": "",
		"systemMainTitle": "",
		"systemSubTitle": ""
	}
}
```


## 版权设置


**接口地址**:`/authority/copyright/set`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "logoBase64": "",
  "copyright": "",
  "systemMainTitle": "",
  "systemSubTitle": ""
}
```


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
	"data": {}
}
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


**请求示例**:


```javascript
{
  "title": "",
  "path": "",
  "component": "",
  "global": true,
  "status": true,
  "sequence": 0,
  "icon": "",
  "parentId": 0,
  "permission": "",
  "keepAlive": true,
  "visible": true,
  "type": "",
  "description": "",
  "business": true,
  "customDefine": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|resourceSaveReq|保存资源|body|true|ResourceSaveReq|ResourceSaveReq|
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|name||TreeLong_name|TreeLong_name|
|id||integer(int64)|integer(int64)|
|parentId||integer(int64)|integer(int64)|
|config||TreeNodeConfig|TreeNodeConfig|
|&emsp;&emsp;idKey||string||
|&emsp;&emsp;parentIdKey||string||
|&emsp;&emsp;weightKey||string||
|&emsp;&emsp;nameKey||string||
|&emsp;&emsp;childrenKey||string||
|&emsp;&emsp;deep||integer(int32)||
|weight||string||
|empty||boolean||


**响应示例**:
```javascript
[
	{
		"name": {
			"empty": true
		},
		"id": 0,
		"parentId": 0,
		"config": {
			"idKey": "",
			"parentIdKey": "",
			"weightKey": "",
			"nameKey": "",
			"childrenKey": "",
			"deep": 0
		},
		"weight": {},
		"empty": true
	}
]
```


## 添加资源


**接口地址**:`/authority/resources/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "title": "",
  "path": "",
  "component": "",
  "global": true,
  "status": true,
  "sequence": 0,
  "icon": "",
  "parentId": 0,
  "permission": "",
  "keepAlive": true,
  "visible": true,
  "type": "",
  "description": "",
  "business": true,
  "customDefine": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|resourceSaveReq|保存资源|body|true|ResourceSaveReq|ResourceSaveReq|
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|records||array|ResourcePageResp|
|&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;permission|权限编码|string||
|&emsp;&emsp;title|名称|string||
|&emsp;&emsp;readonly|是否只读|boolean||
|&emsp;&emsp;parentId|父级ID|integer(int64)||
|&emsp;&emsp;type|资源类型（2=按钮，1=菜单）',可用值:directory,menu,iframe,link,button|string||
|&emsp;&emsp;sequence|排序|integer(int32)||
|&emsp;&emsp;icon|图标|string||
|&emsp;&emsp;path|路径|string||
|&emsp;&emsp;component|组件|string||
|&emsp;&emsp;global|是否全局菜单|boolean||
|&emsp;&emsp;status|状态|boolean||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;description|描述信息|string||
|total||integer(int64)|integer(int64)|
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"size": 0,
	"current": 0,
	"records": [
		{
			"id": 0,
			"permission": "",
			"title": "",
			"readonly": true,
			"parentId": 0,
			"type": "",
			"sequence": 0,
			"icon": "",
			"path": "",
			"component": "",
			"global": true,
			"status": true,
			"createdTime": "",
			"description": ""
		}
	],
	"total": 0,
	"pages": 0
}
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|name||TreeLong_name|TreeLong_name|
|id||integer(int64)|integer(int64)|
|parentId||integer(int64)|integer(int64)|
|config||TreeNodeConfig|TreeNodeConfig|
|&emsp;&emsp;idKey||string||
|&emsp;&emsp;parentIdKey||string||
|&emsp;&emsp;weightKey||string||
|&emsp;&emsp;nameKey||string||
|&emsp;&emsp;childrenKey||string||
|&emsp;&emsp;deep||integer(int32)||
|weight||string||
|empty||boolean||


**响应示例**:
```javascript
[
	{
		"name": {
			"empty": true
		},
		"id": 0,
		"parentId": 0,
		"config": {
			"idKey": "",
			"parentIdKey": "",
			"weightKey": "",
			"nameKey": "",
			"childrenKey": "",
			"deep": 0
		},
		"weight": {},
		"empty": true
	}
]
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|records||array|OptLog|
|&emsp;&emsp;tenantId|租户ID|integer(int64)||
|&emsp;&emsp;tenantCode|租户编码|string||
|&emsp;&emsp;ip|操作IP|string||
|&emsp;&emsp;location|地区信息|string||
|&emsp;&emsp;trace|日志链路追踪id日志标志|string||
|&emsp;&emsp;module|操作模块|string||
|&emsp;&emsp;description|操作描述|string||
|&emsp;&emsp;action|请求方法|string||
|&emsp;&emsp;uri|请求地址|string||
|&emsp;&emsp;httpMethod|HTTP Method|string||
|&emsp;&emsp;request|请求参数|string||
|&emsp;&emsp;response|返回值|string||
|&emsp;&emsp;message|异常描述|string||
|&emsp;&emsp;status|日志状态(true:正常;false:异常)|boolean||
|&emsp;&emsp;startTime|开始时间|string(date-time)||
|&emsp;&emsp;endTime|结束时间|string(date-time)||
|&emsp;&emsp;duration|消耗时间|integer(int64)||
|&emsp;&emsp;browser|浏览器信息|string||
|&emsp;&emsp;engine|浏览器引擎|string||
|&emsp;&emsp;os|操作系统|string||
|&emsp;&emsp;platform|平台|string||
|&emsp;&emsp;createdBy|创建者ID|integer(int64)||
|&emsp;&emsp;createdName|创建者名字|string||
|&emsp;&emsp;token|请求令牌|string||
|&emsp;&emsp;id||integer(int64)||
|total||integer(int64)|integer(int64)|
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|orders||array|OrderItem|
|&emsp;&emsp;column||string||
|&emsp;&emsp;asc||boolean||
|optimizeCountSql||PageOptLog|PageOptLog|
|&emsp;&emsp;records||array|OptLog|
|&emsp;&emsp;&emsp;&emsp;tenantId|租户ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;tenantCode|租户编码|string||
|&emsp;&emsp;&emsp;&emsp;ip|操作IP|string||
|&emsp;&emsp;&emsp;&emsp;location|地区信息|string||
|&emsp;&emsp;&emsp;&emsp;trace|日志链路追踪id日志标志|string||
|&emsp;&emsp;&emsp;&emsp;module|操作模块|string||
|&emsp;&emsp;&emsp;&emsp;description|操作描述|string||
|&emsp;&emsp;&emsp;&emsp;action|请求方法|string||
|&emsp;&emsp;&emsp;&emsp;uri|请求地址|string||
|&emsp;&emsp;&emsp;&emsp;httpMethod|HTTP Method|string||
|&emsp;&emsp;&emsp;&emsp;request|请求参数|string||
|&emsp;&emsp;&emsp;&emsp;response|返回值|string||
|&emsp;&emsp;&emsp;&emsp;message|异常描述|string||
|&emsp;&emsp;&emsp;&emsp;status|日志状态(true:正常;false:异常)|boolean||
|&emsp;&emsp;&emsp;&emsp;startTime|开始时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;endTime|结束时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;duration|消耗时间|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;browser|浏览器信息|string||
|&emsp;&emsp;&emsp;&emsp;engine|浏览器引擎|string||
|&emsp;&emsp;&emsp;&emsp;os|操作系统|string||
|&emsp;&emsp;&emsp;&emsp;platform|平台|string||
|&emsp;&emsp;&emsp;&emsp;createdBy|创建者ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdName|创建者名字|string||
|&emsp;&emsp;&emsp;&emsp;token|请求令牌|string||
|&emsp;&emsp;&emsp;&emsp;id||integer(int64)||
|&emsp;&emsp;total||integer(int64)||
|&emsp;&emsp;size||integer(int64)||
|&emsp;&emsp;current||integer(int64)||
|&emsp;&emsp;orders||array|OrderItem|
|&emsp;&emsp;&emsp;&emsp;column||string||
|&emsp;&emsp;&emsp;&emsp;asc||boolean||
|&emsp;&emsp;optimizeCountSql||PageOptLog|PageOptLog|
|&emsp;&emsp;searchCount||PageOptLog|PageOptLog|
|&emsp;&emsp;optimizeJoinOfCountSql||boolean||
|&emsp;&emsp;maxLimit||integer(int64)||
|&emsp;&emsp;countId||string||
|&emsp;&emsp;pages||integer(int64)||
|searchCount||PageOptLog|PageOptLog|
|&emsp;&emsp;records||array|OptLog|
|&emsp;&emsp;&emsp;&emsp;tenantId|租户ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;tenantCode|租户编码|string||
|&emsp;&emsp;&emsp;&emsp;ip|操作IP|string||
|&emsp;&emsp;&emsp;&emsp;location|地区信息|string||
|&emsp;&emsp;&emsp;&emsp;trace|日志链路追踪id日志标志|string||
|&emsp;&emsp;&emsp;&emsp;module|操作模块|string||
|&emsp;&emsp;&emsp;&emsp;description|操作描述|string||
|&emsp;&emsp;&emsp;&emsp;action|请求方法|string||
|&emsp;&emsp;&emsp;&emsp;uri|请求地址|string||
|&emsp;&emsp;&emsp;&emsp;httpMethod|HTTP Method|string||
|&emsp;&emsp;&emsp;&emsp;request|请求参数|string||
|&emsp;&emsp;&emsp;&emsp;response|返回值|string||
|&emsp;&emsp;&emsp;&emsp;message|异常描述|string||
|&emsp;&emsp;&emsp;&emsp;status|日志状态(true:正常;false:异常)|boolean||
|&emsp;&emsp;&emsp;&emsp;startTime|开始时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;endTime|结束时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;duration|消耗时间|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;browser|浏览器信息|string||
|&emsp;&emsp;&emsp;&emsp;engine|浏览器引擎|string||
|&emsp;&emsp;&emsp;&emsp;os|操作系统|string||
|&emsp;&emsp;&emsp;&emsp;platform|平台|string||
|&emsp;&emsp;&emsp;&emsp;createdBy|创建者ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdName|创建者名字|string||
|&emsp;&emsp;&emsp;&emsp;token|请求令牌|string||
|&emsp;&emsp;&emsp;&emsp;id||integer(int64)||
|&emsp;&emsp;total||integer(int64)||
|&emsp;&emsp;size||integer(int64)||
|&emsp;&emsp;current||integer(int64)||
|&emsp;&emsp;orders||array|OrderItem|
|&emsp;&emsp;&emsp;&emsp;column||string||
|&emsp;&emsp;&emsp;&emsp;asc||boolean||
|&emsp;&emsp;optimizeCountSql||PageOptLog|PageOptLog|
|&emsp;&emsp;searchCount||PageOptLog|PageOptLog|
|&emsp;&emsp;optimizeJoinOfCountSql||boolean||
|&emsp;&emsp;maxLimit||integer(int64)||
|&emsp;&emsp;countId||string||
|&emsp;&emsp;pages||integer(int64)||
|optimizeJoinOfCountSql||boolean||
|maxLimit||integer(int64)|integer(int64)|
|countId||string||
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"records": [
		{
			"tenantId": 0,
			"tenantCode": "",
			"ip": "",
			"location": "",
			"trace": "",
			"module": "",
			"description": "",
			"action": "",
			"uri": "",
			"httpMethod": "",
			"request": "",
			"response": "",
			"message": "",
			"status": true,
			"startTime": "",
			"endTime": "",
			"duration": 0,
			"browser": "",
			"engine": "",
			"os": "",
			"platform": "",
			"createdBy": 0,
			"createdName": "",
			"token": "",
			"id": 0
		}
	],
	"total": 0,
	"size": 0,
	"current": 0,
	"orders": [
		{
			"column": "",
			"asc": true
		}
	],
	"optimizeCountSql": {
		"records": [],
		"total": 0,
		"size": 0,
		"current": 0,
		"orders": [],
		"optimizeCountSql": "",
		"searchCount": "",
		"optimizeJoinOfCountSql": true,
		"maxLimit": 0,
		"countId": "",
		"pages": 0
	},
	"searchCount": {
		"records": [],
		"total": 0,
		"size": 0,
		"current": 0,
		"orders": [],
		"optimizeCountSql": "",
		"searchCount": "",
		"optimizeJoinOfCountSql": true,
		"maxLimit": 0,
		"countId": "",
		"pages": 0
	},
	"optimizeJoinOfCountSql": true,
	"maxLimit": 0,
	"countId": "",
	"pages": 0
}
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



**请求示例**:


```javascript
{
  "tenantId": 0,
  "tenantCode": "",
  "ip": "",
  "location": "",
  "trace": "",
  "module": "",
  "description": "",
  "action": "",
  "uri": "",
  "httpMethod": "",
  "request": "",
  "response": "",
  "message": "",
  "status": true,
  "startTime": "",
  "endTime": "",
  "duration": 0,
  "browser": "",
  "engine": "",
  "os": "",
  "platform": "",
  "createdBy": 0,
  "createdName": "",
  "token": ""
}
```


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



**请求示例**:


```javascript
{
  "productId": 0,
  "tenantId": 0,
  "users": 0,
  "months": 0,
  "licensePrice": 0,
  "totalAmount": 0,
  "discountAmount": 0,
  "statementPrice": 0,
  "statementAmount": 0,
  "startTime": "",
  "endTime": "",
  "paymentStatus": "",
  "description": ""
}
```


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



**请求示例**:


```javascript
{
  "productId": 0,
  "tenantId": 0,
  "users": 0,
  "months": 0,
  "licensePrice": 0,
  "totalAmount": 0,
  "discountAmount": 0,
  "statementPrice": 0,
  "statementAmount": 0,
  "startTime": "",
  "endTime": "",
  "paymentStatus": "",
  "description": ""
}
```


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
|req|分页对象|query|true|PageRequest|PageRequest|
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|records||array|ProductSubscriptionPageResp|
|&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;productId|产品ID|integer(int64)||
|&emsp;&emsp;tenantId|租户ID|integer(int64)||
|&emsp;&emsp;users|用户数量|integer(int32)||
|&emsp;&emsp;months|月数|integer(int32)||
|&emsp;&emsp;licensePrice|用户单价|number||
|&emsp;&emsp;totalAmount|总金额|number||
|&emsp;&emsp;discountAmount|优惠金额|number||
|&emsp;&emsp;statementPrice|结算单价|number||
|&emsp;&emsp;statementAmount|结算金额|number||
|&emsp;&emsp;startTime|开始时间|string(date-time)||
|&emsp;&emsp;endTime|结束时间|string(date-time)||
|&emsp;&emsp;paymentStatus|支付状态(0=待支付;10=部分支付;20=已支付)|string||
|&emsp;&emsp;description|描述|string||
|&emsp;&emsp;createdName|创建人|string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|total||integer(int64)|integer(int64)|
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"size": 0,
	"current": 0,
	"records": [
		{
			"id": 0,
			"productId": 0,
			"tenantId": 0,
			"users": 0,
			"months": 0,
			"licensePrice": 0,
			"totalAmount": 0,
			"discountAmount": 0,
			"statementPrice": 0,
			"statementAmount": 0,
			"startTime": "",
			"endTime": "",
			"paymentStatus": "",
			"description": "",
			"createdName": "",
			"createdTime": ""
		}
	],
	"total": 0,
	"pages": 0
}
```


# 产品定义


## 添加产品


**接口地址**:`/authority/product-definitions`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>添加产品</p>



**请求示例**:


```javascript
{
  "name": "",
  "logo": "",
  "description": ""
}
```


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



**请求示例**:


```javascript
{
  "name": "",
  "logo": "",
  "description": ""
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|menuIdList|菜单ID|array||
|buttonIdList|按钮ID|array||


**响应示例**:
```javascript
{
	"menuIdList": [],
	"buttonIdList": []
}
```


## 产品授权


**接口地址**:`/authority/product-definitions/{id}/permissions`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>产品授权</p>



**请求示例**:


```javascript
{
  "productId": 0,
  "resIdList": []
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|value||string||
|label||string||


**响应示例**:
```javascript
[
	{
		"value": {},
		"label": ""
	}
]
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
|req|分页对象|query|true|PageRequest|PageRequest|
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|records||array|ProductDefinitionPageResp|
|&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;code|产品编码|string||
|&emsp;&emsp;name|产品名称|string||
|&emsp;&emsp;logo|产品Logo链接|string||
|&emsp;&emsp;description|产品详情|string||
|&emsp;&emsp;status|启用状态|boolean||
|&emsp;&emsp;createdName|创建人|string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|total||integer(int64)|integer(int64)|
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"size": 0,
	"current": 0,
	"records": [
		{
			"id": 0,
			"code": "",
			"name": "",
			"logo": "",
			"description": "",
			"status": true,
			"createdName": "",
			"createdTime": ""
		}
	],
	"total": 0,
	"pages": 0
}
```


# 地区管理


## 保存地址 - [DONE] - [Levin]


**接口地址**:`/authority/areas`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>保存地址 - [DONE] - [Levin]</p>



**请求示例**:


```javascript
{
  "id": 0,
  "name": "",
  "level": 0,
  "parentId": 0,
  "longitude": 0,
  "latitude": 0,
  "sequence": 0,
  "source": ""
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|value|节点值|integer(int64)|integer(int64)|
|label|节点名|string||
|level|级别|integer(int32)|integer(int32)|
|parentId|父ID|integer(int64)|integer(int64)|
|isLeaf||boolean||
|longitude|经度|number||
|latitude|纬度|number||


**响应示例**:
```javascript
[
	{
		"value": 0,
		"label": "",
		"level": 0,
		"parentId": 0,
		"isLeaf": true,
		"longitude": 0,
		"latitude": 0
	}
]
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|name||TreeLong_name|TreeLong_name|
|id||integer(int64)|integer(int64)|
|parentId||integer(int64)|integer(int64)|
|config||TreeNodeConfig|TreeNodeConfig|
|&emsp;&emsp;idKey||string||
|&emsp;&emsp;parentIdKey||string||
|&emsp;&emsp;weightKey||string||
|&emsp;&emsp;nameKey||string||
|&emsp;&emsp;childrenKey||string||
|&emsp;&emsp;deep||integer(int32)||
|weight||string||
|empty||boolean||


**响应示例**:
```javascript
[
	{
		"name": {
			"empty": true
		},
		"id": 0,
		"parentId": 0,
		"config": {
			"idKey": "",
			"parentIdKey": "",
			"weightKey": "",
			"nameKey": "",
			"childrenKey": "",
			"deep": 0
		},
		"weight": {},
		"empty": true
	}
]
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|records||array|LoginLog|
|&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;createdBy|创建人ID|integer(int64)||
|&emsp;&emsp;createdName|创建人名称|string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;ip|登录IP|string||
|&emsp;&emsp;tenantId|租户ID|integer(int64)||
|&emsp;&emsp;tenantCode|租户编码|string||
|&emsp;&emsp;principal|登录人账号|string||
|&emsp;&emsp;platform|平台类型|string||
|&emsp;&emsp;engine|引擎类型|string||
|&emsp;&emsp;browser|浏览器名称|string||
|&emsp;&emsp;os|操作系统|string||
|&emsp;&emsp;location|登录地点|string||
|&emsp;&emsp;clientId|客户端ID|string||
|&emsp;&emsp;loginType|登录类型|string||
|total||integer(int64)|integer(int64)|
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|orders||array|OrderItem|
|&emsp;&emsp;column||string||
|&emsp;&emsp;asc||boolean||
|optimizeCountSql||PageLoginLog|PageLoginLog|
|&emsp;&emsp;records||array|LoginLog|
|&emsp;&emsp;&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdBy|创建人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdName|创建人名称|string||
|&emsp;&emsp;&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;ip|登录IP|string||
|&emsp;&emsp;&emsp;&emsp;tenantId|租户ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;tenantCode|租户编码|string||
|&emsp;&emsp;&emsp;&emsp;principal|登录人账号|string||
|&emsp;&emsp;&emsp;&emsp;platform|平台类型|string||
|&emsp;&emsp;&emsp;&emsp;engine|引擎类型|string||
|&emsp;&emsp;&emsp;&emsp;browser|浏览器名称|string||
|&emsp;&emsp;&emsp;&emsp;os|操作系统|string||
|&emsp;&emsp;&emsp;&emsp;location|登录地点|string||
|&emsp;&emsp;&emsp;&emsp;clientId|客户端ID|string||
|&emsp;&emsp;&emsp;&emsp;loginType|登录类型|string||
|&emsp;&emsp;total||integer(int64)||
|&emsp;&emsp;size||integer(int64)||
|&emsp;&emsp;current||integer(int64)||
|&emsp;&emsp;orders||array|OrderItem|
|&emsp;&emsp;&emsp;&emsp;column||string||
|&emsp;&emsp;&emsp;&emsp;asc||boolean||
|&emsp;&emsp;optimizeCountSql||PageLoginLog|PageLoginLog|
|&emsp;&emsp;searchCount||PageLoginLog|PageLoginLog|
|&emsp;&emsp;optimizeJoinOfCountSql||boolean||
|&emsp;&emsp;maxLimit||integer(int64)||
|&emsp;&emsp;countId||string||
|&emsp;&emsp;pages||integer(int64)||
|searchCount||PageLoginLog|PageLoginLog|
|&emsp;&emsp;records||array|LoginLog|
|&emsp;&emsp;&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdBy|创建人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdName|创建人名称|string||
|&emsp;&emsp;&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;ip|登录IP|string||
|&emsp;&emsp;&emsp;&emsp;tenantId|租户ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;tenantCode|租户编码|string||
|&emsp;&emsp;&emsp;&emsp;principal|登录人账号|string||
|&emsp;&emsp;&emsp;&emsp;platform|平台类型|string||
|&emsp;&emsp;&emsp;&emsp;engine|引擎类型|string||
|&emsp;&emsp;&emsp;&emsp;browser|浏览器名称|string||
|&emsp;&emsp;&emsp;&emsp;os|操作系统|string||
|&emsp;&emsp;&emsp;&emsp;location|登录地点|string||
|&emsp;&emsp;&emsp;&emsp;clientId|客户端ID|string||
|&emsp;&emsp;&emsp;&emsp;loginType|登录类型|string||
|&emsp;&emsp;total||integer(int64)||
|&emsp;&emsp;size||integer(int64)||
|&emsp;&emsp;current||integer(int64)||
|&emsp;&emsp;orders||array|OrderItem|
|&emsp;&emsp;&emsp;&emsp;column||string||
|&emsp;&emsp;&emsp;&emsp;asc||boolean||
|&emsp;&emsp;optimizeCountSql||PageLoginLog|PageLoginLog|
|&emsp;&emsp;searchCount||PageLoginLog|PageLoginLog|
|&emsp;&emsp;optimizeJoinOfCountSql||boolean||
|&emsp;&emsp;maxLimit||integer(int64)||
|&emsp;&emsp;countId||string||
|&emsp;&emsp;pages||integer(int64)||
|optimizeJoinOfCountSql||boolean||
|maxLimit||integer(int64)|integer(int64)|
|countId||string||
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"records": [
		{
			"id": 0,
			"createdBy": 0,
			"createdName": "",
			"createdTime": "",
			"ip": "",
			"tenantId": 0,
			"tenantCode": "",
			"principal": "",
			"platform": "",
			"engine": "",
			"browser": "",
			"os": "",
			"location": "",
			"clientId": "",
			"loginType": ""
		}
	],
	"total": 0,
	"size": 0,
	"current": 0,
	"orders": [
		{
			"column": "",
			"asc": true
		}
	],
	"optimizeCountSql": {
		"records": [],
		"total": 0,
		"size": 0,
		"current": 0,
		"orders": [],
		"optimizeCountSql": "",
		"searchCount": "",
		"optimizeJoinOfCountSql": true,
		"maxLimit": 0,
		"countId": "",
		"pages": 0
	},
	"searchCount": {
		"records": [],
		"total": 0,
		"size": 0,
		"current": 0,
		"orders": [],
		"optimizeCountSql": "",
		"searchCount": "",
		"optimizeJoinOfCountSql": true,
		"maxLimit": 0,
		"countId": "",
		"pages": 0
	},
	"optimizeJoinOfCountSql": true,
	"maxLimit": 0,
	"countId": "",
	"pages": 0
}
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


**请求示例**:


```javascript
{
  "title": "",
  "code": "",
  "sequence": 0,
  "orgId": 0,
  "status": true,
  "description": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|stationSaveReq|职位|body|true|StationSaveReq|StationSaveReq|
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


**请求示例**:


```javascript
{
  "title": "",
  "code": "",
  "sequence": 0,
  "orgId": 0,
  "status": true,
  "description": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|stationSaveReq|职位|body|true|StationSaveReq|StationSaveReq|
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|id|ID|integer(int64)|integer(int64)|
|title|名称|string||
|code|岗位编码|string||
|sequence|排序|integer(int32)|integer(int32)|
|orgId|组织ID|integer(int64)|integer(int64)|
|status|状态|boolean||
|description|描述|string||
|createdName|创建人|string||
|createdTime|创建时间|string(date-time)|string(date-time)|


**响应示例**:
```javascript
[
	{
		"id": 0,
		"title": "",
		"code": "",
		"sequence": 0,
		"orgId": 0,
		"status": true,
		"description": "",
		"createdName": "",
		"createdTime": ""
	}
]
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
|req|岗位分页查询|query|true|PositionPageReq|PositionPageReq|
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|records||array|PositionPageResp|
|&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;title|名称|string||
|&emsp;&emsp;code|岗位编码|string||
|&emsp;&emsp;sequence|排序|integer(int32)||
|&emsp;&emsp;orgId|组织ID|integer(int64)||
|&emsp;&emsp;status|状态|boolean||
|&emsp;&emsp;description|描述|string||
|&emsp;&emsp;createdName|创建人|string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|total||integer(int64)|integer(int64)|
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"size": 0,
	"current": 0,
	"records": [
		{
			"id": 0,
			"title": "",
			"code": "",
			"sequence": 0,
			"orgId": 0,
			"status": true,
			"description": "",
			"createdName": "",
			"createdTime": ""
		}
	],
	"total": 0,
	"pages": 0
}
```


# 角色管理


## 编辑角色


**接口地址**:`/authority/roles/{id}`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "id": 0,
  "name": "",
  "code": "",
  "description": "",
  "status": true,
  "readonly": true,
  "scopeType": 0,
  "orgList": [],
  "nameDuplicateCheck": true
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|id|ID|integer(int64)|integer(int64)|
|name|角色名称|string||
|code|角色编码|string||
|readonly|是否内置角色|boolean||
|authority|权限|RoleResResp|RoleResResp|
|&emsp;&emsp;menuIdList|菜单ID|array|integer(int64)|
|&emsp;&emsp;resourceIdList|资源ID|array|integer(int64)|


**响应示例**:
```javascript
{
	"id": 0,
	"name": "",
	"code": "",
	"readonly": true,
	"authority": {
		"menuIdList": [],
		"resourceIdList": []
	}
}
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|menuIdList|菜单ID|array||
|buttonIdList|按钮ID|array||


**响应示例**:
```javascript
{
	"menuIdList": [],
	"buttonIdList": []
}
```


## 分配资源


**接口地址**:`/authority/roles/{roleId}/assign-resources`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "resIdList": [],
  "roleId": 0
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|roleId||path|true|integer(int64)||
|roleResSaveReq|角色的资源|body|true|RoleResSaveReq|RoleResSaveReq|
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


**请求示例**:


```javascript
{
  "userIdList": [],
  "roleId": 0
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|roleId||path|true|integer(int64)||
|roleUserSaveReq|角色分配用户|body|true|RoleUserSaveReq|RoleUserSaveReq|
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|resId|资源ID|integer(int64)|integer(int64)|
|roleId|角色ID|integer(int64)|integer(int64)|


**响应示例**:
```javascript
[
	{
		"resId": 0,
		"roleId": 0
	}
]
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|userRoleDetails||array|UserRoleDetail|
|&emsp;&emsp;id||integer(int64)||
|&emsp;&emsp;nickName||string||
|&emsp;&emsp;username||string||
|originTargetKeys||array||


**响应示例**:
```javascript
{
	"userRoleDetails": [
		{
			"id": 0,
			"nickName": "",
			"username": ""
		}
	],
	"originTargetKeys": []
}
```


## 添加角色


**接口地址**:`/authority/roles/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "id": 0,
  "name": "",
  "code": "",
  "description": "",
  "status": true,
  "readonly": true,
  "scopeType": 0,
  "orgList": [],
  "nameDuplicateCheck": true
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|records||array|RolePageResp|
|&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;tenantId|租户ID|integer(int64)||
|&emsp;&emsp;name|角色名称|string||
|&emsp;&emsp;code|角色编码|string||
|&emsp;&emsp;superRole|超期管理员|boolean||
|&emsp;&emsp;description|描述|string||
|&emsp;&emsp;readonly|内置角色|boolean||
|&emsp;&emsp;status|角色状态|boolean||
|&emsp;&emsp;scopeType|权限范围,可用值:50,40,30,20,10,0|integer(int32)||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|total||integer(int64)|integer(int64)|
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"size": 0,
	"current": 0,
	"records": [
		{
			"id": 0,
			"tenantId": 0,
			"name": "",
			"code": "",
			"superRole": true,
			"description": "",
			"readonly": true,
			"status": true,
			"scopeType": 0,
			"createdTime": ""
		}
	],
	"total": 0,
	"pages": 0
}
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|id|ID|integer(int64)|integer(int64)|
|createdBy|创建人ID|integer(int64)|integer(int64)|
|createdName|创建人名称|string||
|createdTime|创建时间|string(date-time)|string(date-time)|
|tenantId|租户ID|integer(int64)|integer(int64)|
|name|角色名称|string||
|code|角色编码|string||
|superRole|超级角色|boolean||
|description|租户描述|string||
|readonly|是否只读|boolean||
|status|状态(true=启用;false=禁用)|boolean||
|scopeType|权限类型,可用值:50,40,30,20,10,0|integer(int32)|integer(int32)|


**响应示例**:
```javascript
[
	{
		"id": 0,
		"createdBy": 0,
		"createdName": "",
		"createdTime": "",
		"tenantId": 0,
		"name": "",
		"code": "",
		"superRole": true,
		"description": "",
		"readonly": true,
		"status": true,
		"scopeType": 0
	}
]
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|tenantCode|租户编码|string||
|title|标题|string||
|subTitle|子标题|string||
|logo|LOGO|string||
|ext|扩展属性|JSONObject|JSONObject|
|&emsp;&emsp;empty||boolean||


**响应示例**:
```javascript
{
	"tenantCode": "",
	"title": "",
	"subTitle": "",
	"logo": "",
	"ext": {
		"empty": true
	}
}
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|authorizeUrl|授权地址|string||
|state|状态码|string||


**响应示例**:
```javascript
{
	"authorizeUrl": "",
	"state": ""
}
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|accessToken|访问令牌|string||
|tokenType|Token 类型|string||
|refreshToken|刷新令牌|string||
|clientId|客户端ID|string||
|expiresIn|访问令牌失效时间|integer(int64)|integer(int64)|
|refreshExpireIn|刷新令牌失效时间|integer(int64)|integer(int64)|
|scope|scope|array||
|openId|openId|string||


**响应示例**:
```javascript
{
	"accessToken": "",
	"tokenType": "",
	"refreshToken": "",
	"clientId": "",
	"expiresIn": 0,
	"refreshExpireIn": 0,
	"scope": [],
	"openId": ""
}
```


## 微信小程序一键登录


**接口地址**:`/authority/third-auth/wechat-mini-program/one-click-login`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>通过code和phoneCode进行微信小程序一键登录</p>



**请求示例**:


```javascript
{
  "code": "081xxxxx",
  "phoneCode": "081xxxxx",
  "clientId": "mini-program",
  "clientSecret": "mini-program"
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|wechatMiniProgramLoginReq|微信小程序登录请求|body|true|WechatMiniProgramLoginReq|WechatMiniProgramLoginReq|
|&emsp;&emsp;code|微信小程序登录code||true|string||
|&emsp;&emsp;phoneCode|微信小程序手机号授权code||false|string||
|&emsp;&emsp;clientId|客户端ID||true|string||
|&emsp;&emsp;clientSecret|客户端密钥||true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|LoginResp|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|accessToken|访问令牌|string||
|tokenType|Token 类型|string||
|refreshToken|刷新令牌|string||
|clientId|客户端ID|string||
|expiresIn|访问令牌失效时间|integer(int64)|integer(int64)|
|refreshExpireIn|刷新令牌失效时间|integer(int64)|integer(int64)|
|scope|scope|array||
|openId|openId|string||


**响应示例**:
```javascript
{
	"accessToken": "",
	"tokenType": "",
	"refreshToken": "",
	"clientId": "",
	"expiresIn": 0,
	"refreshExpireIn": 0,
	"scope": [],
	"openId": ""
}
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


**请求示例**:


```javascript
{
  "name": "",
  "dbType": "",
  "username": "",
  "password": "",
  "host": "",
  "driverClassName": "",
  "description": "",
  "locked": true
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|id|ID|integer(int64)|integer(int64)|
|createdBy|创建人ID|integer(int64)|integer(int64)|
|createdName|创建人名称|string||
|createdTime|创建时间|string(date-time)|string(date-time)|
|lastModifiedTime|最后修改时间|string(date-time)|string(date-time)|
|lastModifiedBy|最后修改人ID|integer(int64)|integer(int64)|
|lastModifiedName|最后修改人名称|string||
|deleted|逻辑删除|boolean||
|name|连接名|string||
|dbType|数据库类型(只支持Mysql)|string||
|driverClassName|驱动类名|string||
|username|用户名|string||
|password|密码|string||
|host|host|string||
|locked|是否禁用|boolean||
|description|描述|string||


**响应示例**:
```javascript
[
	{
		"id": 0,
		"createdBy": 0,
		"createdName": "",
		"createdTime": "",
		"lastModifiedTime": "",
		"lastModifiedBy": 0,
		"lastModifiedName": "",
		"deleted": true,
		"name": "",
		"dbType": "",
		"driverClassName": "",
		"username": "",
		"password": "",
		"host": "",
		"locked": true,
		"description": ""
	}
]
```


## 添加数据源


**接口地址**:`/authority/db-setting/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "name": "",
  "dbType": "",
  "username": "",
  "password": "",
  "host": "",
  "driverClassName": "",
  "description": "",
  "locked": true
}
```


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
|pageRequest|分页对象|query|true|PageRequest|PageRequest|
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|records||array|DbSetting|
|&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;createdBy|创建人ID|integer(int64)||
|&emsp;&emsp;createdName|创建人名称|string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;lastModifiedTime|最后修改时间|string(date-time)||
|&emsp;&emsp;lastModifiedBy|最后修改人ID|integer(int64)||
|&emsp;&emsp;lastModifiedName|最后修改人名称|string||
|&emsp;&emsp;deleted|逻辑删除|boolean||
|&emsp;&emsp;name|连接名|string||
|&emsp;&emsp;dbType|数据库类型(只支持Mysql)|string||
|&emsp;&emsp;driverClassName|驱动类名|string||
|&emsp;&emsp;username|用户名|string||
|&emsp;&emsp;password|密码|string||
|&emsp;&emsp;host|host|string||
|&emsp;&emsp;locked|是否禁用|boolean||
|&emsp;&emsp;description|描述|string||
|total||integer(int64)|integer(int64)|
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|orders||array|OrderItem|
|&emsp;&emsp;column||string||
|&emsp;&emsp;asc||boolean||
|optimizeCountSql||PageDbSetting|PageDbSetting|
|&emsp;&emsp;records||array|DbSetting|
|&emsp;&emsp;&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdBy|创建人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdName|创建人名称|string||
|&emsp;&emsp;&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedTime|最后修改时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedBy|最后修改人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedName|最后修改人名称|string||
|&emsp;&emsp;&emsp;&emsp;deleted|逻辑删除|boolean||
|&emsp;&emsp;&emsp;&emsp;name|连接名|string||
|&emsp;&emsp;&emsp;&emsp;dbType|数据库类型(只支持Mysql)|string||
|&emsp;&emsp;&emsp;&emsp;driverClassName|驱动类名|string||
|&emsp;&emsp;&emsp;&emsp;username|用户名|string||
|&emsp;&emsp;&emsp;&emsp;password|密码|string||
|&emsp;&emsp;&emsp;&emsp;host|host|string||
|&emsp;&emsp;&emsp;&emsp;locked|是否禁用|boolean||
|&emsp;&emsp;&emsp;&emsp;description|描述|string||
|&emsp;&emsp;total||integer(int64)||
|&emsp;&emsp;size||integer(int64)||
|&emsp;&emsp;current||integer(int64)||
|&emsp;&emsp;orders||array|OrderItem|
|&emsp;&emsp;&emsp;&emsp;column||string||
|&emsp;&emsp;&emsp;&emsp;asc||boolean||
|&emsp;&emsp;optimizeCountSql||PageDbSetting|PageDbSetting|
|&emsp;&emsp;searchCount||PageDbSetting|PageDbSetting|
|&emsp;&emsp;optimizeJoinOfCountSql||boolean||
|&emsp;&emsp;maxLimit||integer(int64)||
|&emsp;&emsp;countId||string||
|&emsp;&emsp;pages||integer(int64)||
|searchCount||PageDbSetting|PageDbSetting|
|&emsp;&emsp;records||array|DbSetting|
|&emsp;&emsp;&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdBy|创建人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdName|创建人名称|string||
|&emsp;&emsp;&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedTime|最后修改时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedBy|最后修改人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedName|最后修改人名称|string||
|&emsp;&emsp;&emsp;&emsp;deleted|逻辑删除|boolean||
|&emsp;&emsp;&emsp;&emsp;name|连接名|string||
|&emsp;&emsp;&emsp;&emsp;dbType|数据库类型(只支持Mysql)|string||
|&emsp;&emsp;&emsp;&emsp;driverClassName|驱动类名|string||
|&emsp;&emsp;&emsp;&emsp;username|用户名|string||
|&emsp;&emsp;&emsp;&emsp;password|密码|string||
|&emsp;&emsp;&emsp;&emsp;host|host|string||
|&emsp;&emsp;&emsp;&emsp;locked|是否禁用|boolean||
|&emsp;&emsp;&emsp;&emsp;description|描述|string||
|&emsp;&emsp;total||integer(int64)||
|&emsp;&emsp;size||integer(int64)||
|&emsp;&emsp;current||integer(int64)||
|&emsp;&emsp;orders||array|OrderItem|
|&emsp;&emsp;&emsp;&emsp;column||string||
|&emsp;&emsp;&emsp;&emsp;asc||boolean||
|&emsp;&emsp;optimizeCountSql||PageDbSetting|PageDbSetting|
|&emsp;&emsp;searchCount||PageDbSetting|PageDbSetting|
|&emsp;&emsp;optimizeJoinOfCountSql||boolean||
|&emsp;&emsp;maxLimit||integer(int64)||
|&emsp;&emsp;countId||string||
|&emsp;&emsp;pages||integer(int64)||
|optimizeJoinOfCountSql||boolean||
|maxLimit||integer(int64)|integer(int64)|
|countId||string||
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"records": [
		{
			"id": 0,
			"createdBy": 0,
			"createdName": "",
			"createdTime": "",
			"lastModifiedTime": "",
			"lastModifiedBy": 0,
			"lastModifiedName": "",
			"deleted": true,
			"name": "",
			"dbType": "",
			"driverClassName": "",
			"username": "",
			"password": "",
			"host": "",
			"locked": true,
			"description": ""
		}
	],
	"total": 0,
	"size": 0,
	"current": 0,
	"orders": [
		{
			"column": "",
			"asc": true
		}
	],
	"optimizeCountSql": {
		"records": [],
		"total": 0,
		"size": 0,
		"current": 0,
		"orders": [],
		"optimizeCountSql": "",
		"searchCount": "",
		"optimizeJoinOfCountSql": true,
		"maxLimit": 0,
		"countId": "",
		"pages": 0
	},
	"searchCount": {
		"records": [],
		"total": 0,
		"size": 0,
		"current": 0,
		"orders": [],
		"optimizeCountSql": "",
		"searchCount": "",
		"optimizeJoinOfCountSql": true,
		"maxLimit": 0,
		"countId": "",
		"pages": 0
	},
	"optimizeJoinOfCountSql": true,
	"maxLimit": 0,
	"countId": "",
	"pages": 0
}
```


# 微信登录管理


## 微信用户登录


**接口地址**:`/authority/wechat/login`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>微信用户登录</p>



**请求示例**:


```javascript
{
  "tenantCode": "0000",
  "userId": 123,
  "userUid": "xxx",
  "userName": "张三",
  "unionid": "xxx",
  "openid": "xxx"
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|wechatLoginReq|登录类|body|true|WechatLoginReq|WechatLoginReq|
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|accessToken|访问令牌|string||


**响应示例**:
```javascript
{
	"accessToken": ""
}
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|value||string||
|label||string||


**响应示例**:
```javascript
[
	{
		"value": "",
		"label": ""
	}
]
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|records||array|SysDictItem|
|&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;createdBy|创建人ID|integer(int64)||
|&emsp;&emsp;createdName|创建人名称|string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;lastModifiedTime|最后修改时间|string(date-time)||
|&emsp;&emsp;lastModifiedBy|最后修改人ID|integer(int64)||
|&emsp;&emsp;lastModifiedName|最后修改人名称|string||
|&emsp;&emsp;deleted|逻辑删除|boolean||
|&emsp;&emsp;dictId|字典ID|integer(int64)||
|&emsp;&emsp;dictCode|字典编码|string||
|&emsp;&emsp;value|编码|string||
|&emsp;&emsp;label|名称|string||
|&emsp;&emsp;status|状态|boolean||
|&emsp;&emsp;description|描述|string||
|&emsp;&emsp;sequence|排序|integer(int32)||
|total||integer(int64)|integer(int64)|
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|orders||array|OrderItem|
|&emsp;&emsp;column||string||
|&emsp;&emsp;asc||boolean||
|optimizeCountSql||PageSysDictItem|PageSysDictItem|
|&emsp;&emsp;records||array|SysDictItem|
|&emsp;&emsp;&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdBy|创建人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdName|创建人名称|string||
|&emsp;&emsp;&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedTime|最后修改时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedBy|最后修改人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedName|最后修改人名称|string||
|&emsp;&emsp;&emsp;&emsp;deleted|逻辑删除|boolean||
|&emsp;&emsp;&emsp;&emsp;dictId|字典ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;dictCode|字典编码|string||
|&emsp;&emsp;&emsp;&emsp;value|编码|string||
|&emsp;&emsp;&emsp;&emsp;label|名称|string||
|&emsp;&emsp;&emsp;&emsp;status|状态|boolean||
|&emsp;&emsp;&emsp;&emsp;description|描述|string||
|&emsp;&emsp;&emsp;&emsp;sequence|排序|integer(int32)||
|&emsp;&emsp;total||integer(int64)||
|&emsp;&emsp;size||integer(int64)||
|&emsp;&emsp;current||integer(int64)||
|&emsp;&emsp;orders||array|OrderItem|
|&emsp;&emsp;&emsp;&emsp;column||string||
|&emsp;&emsp;&emsp;&emsp;asc||boolean||
|&emsp;&emsp;optimizeCountSql||PageSysDictItem|PageSysDictItem|
|&emsp;&emsp;searchCount||PageSysDictItem|PageSysDictItem|
|&emsp;&emsp;optimizeJoinOfCountSql||boolean||
|&emsp;&emsp;maxLimit||integer(int64)||
|&emsp;&emsp;countId||string||
|&emsp;&emsp;pages||integer(int64)||
|searchCount||PageSysDictItem|PageSysDictItem|
|&emsp;&emsp;records||array|SysDictItem|
|&emsp;&emsp;&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdBy|创建人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdName|创建人名称|string||
|&emsp;&emsp;&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedTime|最后修改时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedBy|最后修改人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedName|最后修改人名称|string||
|&emsp;&emsp;&emsp;&emsp;deleted|逻辑删除|boolean||
|&emsp;&emsp;&emsp;&emsp;dictId|字典ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;dictCode|字典编码|string||
|&emsp;&emsp;&emsp;&emsp;value|编码|string||
|&emsp;&emsp;&emsp;&emsp;label|名称|string||
|&emsp;&emsp;&emsp;&emsp;status|状态|boolean||
|&emsp;&emsp;&emsp;&emsp;description|描述|string||
|&emsp;&emsp;&emsp;&emsp;sequence|排序|integer(int32)||
|&emsp;&emsp;total||integer(int64)||
|&emsp;&emsp;size||integer(int64)||
|&emsp;&emsp;current||integer(int64)||
|&emsp;&emsp;orders||array|OrderItem|
|&emsp;&emsp;&emsp;&emsp;column||string||
|&emsp;&emsp;&emsp;&emsp;asc||boolean||
|&emsp;&emsp;optimizeCountSql||PageSysDictItem|PageSysDictItem|
|&emsp;&emsp;searchCount||PageSysDictItem|PageSysDictItem|
|&emsp;&emsp;optimizeJoinOfCountSql||boolean||
|&emsp;&emsp;maxLimit||integer(int64)||
|&emsp;&emsp;countId||string||
|&emsp;&emsp;pages||integer(int64)||
|optimizeJoinOfCountSql||boolean||
|maxLimit||integer(int64)|integer(int64)|
|countId||string||
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"records": [
		{
			"id": 0,
			"createdBy": 0,
			"createdName": "",
			"createdTime": "",
			"lastModifiedTime": "",
			"lastModifiedBy": 0,
			"lastModifiedName": "",
			"deleted": true,
			"dictId": 0,
			"dictCode": "",
			"value": "",
			"label": "",
			"status": true,
			"description": "",
			"sequence": 0
		}
	],
	"total": 0,
	"size": 0,
	"current": 0,
	"orders": [
		{
			"column": "",
			"asc": true
		}
	],
	"optimizeCountSql": {
		"records": [],
		"total": 0,
		"size": 0,
		"current": 0,
		"orders": [],
		"optimizeCountSql": "",
		"searchCount": "",
		"optimizeJoinOfCountSql": true,
		"maxLimit": 0,
		"countId": "",
		"pages": 0
	},
	"searchCount": {
		"records": [],
		"total": 0,
		"size": 0,
		"current": 0,
		"orders": [],
		"optimizeCountSql": "",
		"searchCount": "",
		"optimizeJoinOfCountSql": true,
		"maxLimit": 0,
		"countId": "",
		"pages": 0
	},
	"optimizeJoinOfCountSql": true,
	"maxLimit": 0,
	"countId": "",
	"pages": 0
}
```


## 添加字典子项


**接口地址**:`/authority/dict/{dict_id}/items`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>添加字典子项 - [DONE] - [Levin]</p>



**请求示例**:


```javascript
{
  "dictCode": "",
  "label": "",
  "value": "",
  "status": true,
  "description": ""
}
```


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



**请求示例**:


```javascript
{
  "dictCode": "",
  "label": "",
  "value": "",
  "status": true,
  "description": ""
}
```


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



**请求示例**:


```javascript
{
  "code": "",
  "type": 0,
  "name": "",
  "description": ""
}
```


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



**请求示例**:


```javascript
{
  "code": "",
  "type": 0,
  "name": "",
  "description": ""
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|id|ID|integer(int64)|integer(int64)|
|name|名称|string||
|code|编码|string||
|description|描述|string||
|type|字典类型 0=平台字典;1=租户字典|integer(int32)|integer(int32)|


**响应示例**:
```javascript
[
	{
		"id": 0,
		"name": "",
		"code": "",
		"description": "",
		"type": 0
	}
]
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|id|模板ID|integer(int64)|integer(int64)|
|code|模板编码|string||
|name|模板名称|string||
|type|类型|string||
|subject|消息标题（如邮件标题）|string||
|content|消息内容模板，支持占位符|string||
|createdName|创建人|string||
|createdTime|创建时间|string(date-time)|string(date-time)|
|variables||array||


**响应示例**:
```javascript
{
	"id": 0,
	"code": "",
	"name": "",
	"type": "",
	"subject": "",
	"content": "",
	"createdName": "",
	"createdTime": "",
	"variables": []
}
```


## 编辑模板


**接口地址**:`/authority/message-template/{id}/modify`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "code": "",
  "name": "",
  "type": [],
  "subject": "",
  "content": ""
}
```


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


**请求示例**:


```javascript
{
  "code": "",
  "name": "",
  "type": [],
  "subject": "",
  "content": ""
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|records||array|MessageTemplatePageResp|
|&emsp;&emsp;id|模板ID|integer(int64)||
|&emsp;&emsp;code|模板编码|string||
|&emsp;&emsp;name|模板名称|string||
|&emsp;&emsp;type|类型|array|string|
|&emsp;&emsp;subject|消息标题（如邮件标题）|string||
|&emsp;&emsp;content|消息内容模板，支持占位符|string||
|&emsp;&emsp;createdName|创建人|string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|total||integer(int64)|integer(int64)|
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"size": 0,
	"current": 0,
	"records": [
		{
			"id": 0,
			"code": "",
			"name": "",
			"type": [],
			"subject": "",
			"content": "",
			"createdName": "",
			"createdTime": ""
		}
	],
	"total": 0,
	"pages": 0
}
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|id|ID|integer(int64)|integer(int64)|
|title|标题|string||
|type|类型|string||
|status|状态(0=禁用;1=启用)|boolean||
|setting|设置|JSONObject|JSONObject|
|&emsp;&emsp;empty||boolean||
|tenantId|租户ID|integer(int64)|integer(int64)|
|description|描述信息|string||


**响应示例**:
```javascript
{
	"id": 0,
	"title": "",
	"type": "",
	"status": true,
	"setting": {
		"empty": true
	},
	"tenantId": 0,
	"description": ""
}
```


## 渠道设置


**接口地址**:`/authority/message-channel/setting`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "id": 0,
  "title": "",
  "type": "",
  "status": true,
  "setting": {
    "empty": true
  },
  "description": ""
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|records||array|MessageNotifyPageResp|
|&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;title|标题|string||
|&emsp;&emsp;type|消息类型|string||
|&emsp;&emsp;templateId|消息模板ID|integer(int64)||
|&emsp;&emsp;variables|消息变量|string||
|&emsp;&emsp;content|内容|string||
|&emsp;&emsp;userId|接收用户ID|integer(int64)||
|&emsp;&emsp;nickname|订阅人|string||
|&emsp;&emsp;createdName|创建人|string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|total||integer(int64)|integer(int64)|
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"size": 0,
	"current": 0,
	"records": [
		{
			"id": 0,
			"title": "",
			"type": "",
			"templateId": 0,
			"variables": "",
			"content": "",
			"userId": 0,
			"nickname": "",
			"createdName": "",
			"createdTime": ""
		}
	],
	"total": 0,
	"pages": 0
}
```


## 消息通知


**接口地址**:`/authority/message-notify/publish`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "templateId": 0,
  "subscriberType": 0,
  "subscriberIdList": [],
  "variables": {
    "empty": true
  }
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|records||array|MessageNotifyPageResp|
|&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;title|标题|string||
|&emsp;&emsp;type|消息类型|string||
|&emsp;&emsp;templateId|消息模板ID|integer(int64)||
|&emsp;&emsp;variables|消息变量|string||
|&emsp;&emsp;content|内容|string||
|&emsp;&emsp;userId|接收用户ID|integer(int64)||
|&emsp;&emsp;nickname|订阅人|string||
|&emsp;&emsp;createdName|创建人|string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|total||integer(int64)|integer(int64)|
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"size": 0,
	"current": 0,
	"records": [
		{
			"id": 0,
			"title": "",
			"type": "",
			"templateId": 0,
			"variables": "",
			"content": "",
			"userId": 0,
			"nickname": "",
			"createdName": "",
			"createdTime": ""
		}
	],
	"total": 0,
	"pages": 0
}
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|captchaId|验证码ID|string||
|imageData|验证码BASE64|string||


**响应示例**:
```javascript
{
	"captchaId": "",
	"imageData": ""
}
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



**请求示例**:


```javascript
{
  "dictCode": "",
  "label": "",
  "value": "",
  "status": true,
  "description": ""
}
```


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



**请求示例**:


```javascript
{
  "dictCode": "",
  "label": "",
  "value": "",
  "status": true,
  "description": ""
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|records||array|TenantDictItem|
|&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;createdBy|创建人ID|integer(int64)||
|&emsp;&emsp;createdName|创建人名称|string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;lastModifiedTime|最后修改时间|string(date-time)||
|&emsp;&emsp;lastModifiedBy|最后修改人ID|integer(int64)||
|&emsp;&emsp;lastModifiedName|最后修改人名称|string||
|&emsp;&emsp;deleted|逻辑删除|boolean||
|&emsp;&emsp;dictId|字典ID|integer(int64)||
|&emsp;&emsp;dictCode|字典ID|string||
|&emsp;&emsp;readonly|是否只读|boolean||
|&emsp;&emsp;value|编码|string||
|&emsp;&emsp;label|名称|string||
|&emsp;&emsp;status|状态|boolean||
|&emsp;&emsp;description|描述|string||
|&emsp;&emsp;sequence|排序|integer(int32)||
|&emsp;&emsp;tenantId|租户ID|integer(int64)||
|total||integer(int64)|integer(int64)|
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|orders||array|OrderItem|
|&emsp;&emsp;column||string||
|&emsp;&emsp;asc||boolean||
|optimizeCountSql||PageTenantDictItem|PageTenantDictItem|
|&emsp;&emsp;records||array|TenantDictItem|
|&emsp;&emsp;&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdBy|创建人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdName|创建人名称|string||
|&emsp;&emsp;&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedTime|最后修改时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedBy|最后修改人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedName|最后修改人名称|string||
|&emsp;&emsp;&emsp;&emsp;deleted|逻辑删除|boolean||
|&emsp;&emsp;&emsp;&emsp;dictId|字典ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;dictCode|字典ID|string||
|&emsp;&emsp;&emsp;&emsp;readonly|是否只读|boolean||
|&emsp;&emsp;&emsp;&emsp;value|编码|string||
|&emsp;&emsp;&emsp;&emsp;label|名称|string||
|&emsp;&emsp;&emsp;&emsp;status|状态|boolean||
|&emsp;&emsp;&emsp;&emsp;description|描述|string||
|&emsp;&emsp;&emsp;&emsp;sequence|排序|integer(int32)||
|&emsp;&emsp;&emsp;&emsp;tenantId|租户ID|integer(int64)||
|&emsp;&emsp;total||integer(int64)||
|&emsp;&emsp;size||integer(int64)||
|&emsp;&emsp;current||integer(int64)||
|&emsp;&emsp;orders||array|OrderItem|
|&emsp;&emsp;&emsp;&emsp;column||string||
|&emsp;&emsp;&emsp;&emsp;asc||boolean||
|&emsp;&emsp;optimizeCountSql||PageTenantDictItem|PageTenantDictItem|
|&emsp;&emsp;searchCount||PageTenantDictItem|PageTenantDictItem|
|&emsp;&emsp;optimizeJoinOfCountSql||boolean||
|&emsp;&emsp;maxLimit||integer(int64)||
|&emsp;&emsp;countId||string||
|&emsp;&emsp;pages||integer(int64)||
|searchCount||PageTenantDictItem|PageTenantDictItem|
|&emsp;&emsp;records||array|TenantDictItem|
|&emsp;&emsp;&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdBy|创建人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdName|创建人名称|string||
|&emsp;&emsp;&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedTime|最后修改时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedBy|最后修改人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;lastModifiedName|最后修改人名称|string||
|&emsp;&emsp;&emsp;&emsp;deleted|逻辑删除|boolean||
|&emsp;&emsp;&emsp;&emsp;dictId|字典ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;dictCode|字典ID|string||
|&emsp;&emsp;&emsp;&emsp;readonly|是否只读|boolean||
|&emsp;&emsp;&emsp;&emsp;value|编码|string||
|&emsp;&emsp;&emsp;&emsp;label|名称|string||
|&emsp;&emsp;&emsp;&emsp;status|状态|boolean||
|&emsp;&emsp;&emsp;&emsp;description|描述|string||
|&emsp;&emsp;&emsp;&emsp;sequence|排序|integer(int32)||
|&emsp;&emsp;&emsp;&emsp;tenantId|租户ID|integer(int64)||
|&emsp;&emsp;total||integer(int64)||
|&emsp;&emsp;size||integer(int64)||
|&emsp;&emsp;current||integer(int64)||
|&emsp;&emsp;orders||array|OrderItem|
|&emsp;&emsp;&emsp;&emsp;column||string||
|&emsp;&emsp;&emsp;&emsp;asc||boolean||
|&emsp;&emsp;optimizeCountSql||PageTenantDictItem|PageTenantDictItem|
|&emsp;&emsp;searchCount||PageTenantDictItem|PageTenantDictItem|
|&emsp;&emsp;optimizeJoinOfCountSql||boolean||
|&emsp;&emsp;maxLimit||integer(int64)||
|&emsp;&emsp;countId||string||
|&emsp;&emsp;pages||integer(int64)||
|optimizeJoinOfCountSql||boolean||
|maxLimit||integer(int64)|integer(int64)|
|countId||string||
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"records": [
		{
			"id": 0,
			"createdBy": 0,
			"createdName": "",
			"createdTime": "",
			"lastModifiedTime": "",
			"lastModifiedBy": 0,
			"lastModifiedName": "",
			"deleted": true,
			"dictId": 0,
			"dictCode": "",
			"readonly": true,
			"value": "",
			"label": "",
			"status": true,
			"description": "",
			"sequence": 0,
			"tenantId": 0
		}
	],
	"total": 0,
	"size": 0,
	"current": 0,
	"orders": [
		{
			"column": "",
			"asc": true
		}
	],
	"optimizeCountSql": {
		"records": [],
		"total": 0,
		"size": 0,
		"current": 0,
		"orders": [],
		"optimizeCountSql": "",
		"searchCount": "",
		"optimizeJoinOfCountSql": true,
		"maxLimit": 0,
		"countId": "",
		"pages": 0
	},
	"searchCount": {
		"records": [],
		"total": 0,
		"size": 0,
		"current": 0,
		"orders": [],
		"optimizeCountSql": "",
		"searchCount": "",
		"optimizeJoinOfCountSql": true,
		"maxLimit": 0,
		"countId": "",
		"pages": 0
	},
	"optimizeJoinOfCountSql": true,
	"maxLimit": 0,
	"countId": "",
	"pages": 0
}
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|value||string||
|label||string||


**响应示例**:
```javascript
[
	{
		"value": "",
		"label": ""
	}
]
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



**请求示例**:


```javascript
{
  "code": "",
  "name": "",
  "description": ""
}
```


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



**请求示例**:


```javascript
{
  "code": "",
  "name": "",
  "description": ""
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|key|ID|integer(int64)|integer(int64)|
|id|ID|integer(int64)|integer(int64)|
|title|名称|string||
|name|名称|string||
|code|编码|string||
|sequence|排序|integer(int32)|integer(int32)|
|status|状态|boolean||
|description|描述|string||


**响应示例**:
```javascript
[
	{
		"key": 0,
		"id": 0,
		"title": "",
		"name": "",
		"code": "",
		"sequence": 0,
		"status": true,
		"description": ""
	}
]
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


**请求示例**:


```javascript
{
  "nickName": "",
  "orgId": 0,
  "positionId": 0,
  "email": "",
  "mobile": "",
  "sex": "",
  "status": true,
  "avatar": "",
  "nation": "",
  "education": "",
  "positionStatus": "",
  "description": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|userUpdateReq|用户编辑DTO|body|true|UserUpdateReq|UserUpdateReq|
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|id|ID|integer(int64)|integer(int64)|
|username|账号|string||
|tenantId|租户ID|integer(int64)|integer(int64)|
|nickName|昵称|string||
|idCard|身份证|string||
|email|邮箱|string||
|mobile|手机号|string||
|sex|性别,可用值:0,1,2|string||
|avatar|头像|string||
|readonly|是否只读|boolean||
|status|状态|boolean||
|nation|民族|string||
|nationName|民族|string||
|education|学历|string||
|birthday|生日|string(date)|string(date)|
|orgId|机构ID|integer(int64)|integer(int64)|
|positionId|岗位ID|integer(int64)|integer(int64)|
|positionStatus|职位状态|string||
|description|描述|string||
|createdTime|创建时间|string(date-time)|string(date-time)|


**响应示例**:
```javascript
{
	"id": 0,
	"username": "",
	"tenantId": 0,
	"nickName": "",
	"idCard": "",
	"email": "",
	"mobile": "",
	"sex": "",
	"avatar": "",
	"readonly": true,
	"status": true,
	"nation": "",
	"nationName": "",
	"education": "",
	"birthday": "",
	"orgId": 0,
	"positionId": 0,
	"positionStatus": "",
	"description": "",
	"createdTime": ""
}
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|id|ID|integer(int64)|integer(int64)|
|username|账号|string||
|tenantId|租户ID|integer(int64)|integer(int64)|
|nickName|昵称|string||
|idCard|身份证|string||
|email|邮箱|string||
|mobile|手机号|string||
|sex|性别,可用值:0,1,2|string||
|avatar|头像|string||
|readonly|是否只读|boolean||
|status|状态|boolean||
|nation|民族|string||
|nationName|民族|string||
|education|学历|string||
|birthday|生日|string(date)|string(date)|
|orgId|机构ID|integer(int64)|integer(int64)|
|positionId|岗位ID|integer(int64)|integer(int64)|
|positionStatus|职位状态|string||
|description|描述|string||
|createdTime|创建时间|string(date-time)|string(date-time)|


**响应示例**:
```javascript
{
	"id": 0,
	"username": "",
	"tenantId": 0,
	"nickName": "",
	"idCard": "",
	"email": "",
	"mobile": "",
	"sex": "",
	"avatar": "",
	"readonly": true,
	"status": true,
	"nation": "",
	"nationName": "",
	"education": "",
	"birthday": "",
	"orgId": 0,
	"positionId": 0,
	"positionStatus": "",
	"description": "",
	"createdTime": ""
}
```


## 添加用户


**接口地址**:`/authority/users/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "id": 0,
  "username": "",
  "password": "",
  "nickName": "",
  "orgId": 0,
  "positionId": 0,
  "email": "",
  "mobile": "",
  "sex": "",
  "status": true,
  "avatar": "",
  "nation": "",
  "education": "",
  "positionStatus": "",
  "description": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|userSaveReq|保存用户信息实体|body|true|UserSaveReq|UserSaveReq|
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


**请求示例**:


```javascript
{
  "current": 1,
  "size": 20,
  "column": "id",
  "asc": true,
  "keyword": "",
  "sex": "",
  "email": "",
  "orgId": 0,
  "mobile": "",
  "status": true,
  "education": ""
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|id|ID|integer(int64)|integer(int64)|
|username|账号|string||
|tenantId|租户ID|integer(int64)|integer(int64)|
|nickName|昵称|string||
|idCard|身份证|string||
|email|邮箱|string||
|mobile|手机号|string||
|sex|性别,可用值:0,1,2|string||
|avatar|头像|string||
|readonly|是否只读|boolean||
|status|状态|boolean||
|nation|民族|string||
|nationName|民族|string||
|education|学历|string||
|birthday|生日|string(date)|string(date)|
|orgId|机构ID|integer(int64)|integer(int64)|
|positionId|岗位ID|integer(int64)|integer(int64)|
|positionStatus|职位状态|string||
|description|描述|string||
|createdTime|创建时间|string(date-time)|string(date-time)|


**响应示例**:
```javascript
[
	{
		"id": 0,
		"username": "",
		"tenantId": 0,
		"nickName": "",
		"idCard": "",
		"email": "",
		"mobile": "",
		"sex": "",
		"avatar": "",
		"readonly": true,
		"status": true,
		"nation": "",
		"nationName": "",
		"education": "",
		"birthday": "",
		"orgId": 0,
		"positionId": 0,
		"positionStatus": "",
		"description": "",
		"createdTime": ""
	}
]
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|id|ID|integer(int64)|integer(int64)|
|username|账号|string||
|tenantId|租户ID|integer(int64)|integer(int64)|
|nickName|昵称|string||
|idCard|身份证|string||
|email|邮箱|string||
|mobile|手机号|string||
|sex|性别,可用值:0,1,2|string||
|avatar|头像|string||
|readonly|是否只读|boolean||
|status|状态|boolean||
|nation|民族|string||
|nationName|民族|string||
|education|学历|string||
|birthday|生日|string(date)|string(date)|
|orgId|机构ID|integer(int64)|integer(int64)|
|positionId|岗位ID|integer(int64)|integer(int64)|
|positionStatus|职位状态|string||
|description|描述|string||
|createdTime|创建时间|string(date-time)|string(date-time)|


**响应示例**:
```javascript
[
	{
		"id": 0,
		"username": "",
		"tenantId": 0,
		"nickName": "",
		"idCard": "",
		"email": "",
		"mobile": "",
		"sex": "",
		"avatar": "",
		"readonly": true,
		"status": true,
		"nation": "",
		"nationName": "",
		"education": "",
		"birthday": "",
		"orgId": 0,
		"positionId": 0,
		"positionStatus": "",
		"description": "",
		"createdTime": ""
	}
]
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|records||array|UserResp|
|&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;username|账号|string||
|&emsp;&emsp;tenantId|租户ID|integer(int64)||
|&emsp;&emsp;nickName|昵称|string||
|&emsp;&emsp;idCard|身份证|string||
|&emsp;&emsp;email|邮箱|string||
|&emsp;&emsp;mobile|手机号|string||
|&emsp;&emsp;sex|性别,可用值:0,1,2|string||
|&emsp;&emsp;avatar|头像|string||
|&emsp;&emsp;readonly|是否只读|boolean||
|&emsp;&emsp;status|状态|boolean||
|&emsp;&emsp;nation|民族|string||
|&emsp;&emsp;nationName|民族|string||
|&emsp;&emsp;education|学历|string||
|&emsp;&emsp;birthday|生日|string(date)||
|&emsp;&emsp;orgId|机构ID|integer(int64)||
|&emsp;&emsp;positionId|岗位ID|integer(int64)||
|&emsp;&emsp;positionStatus|职位状态|string||
|&emsp;&emsp;description|描述|string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|total||integer(int64)|integer(int64)|
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"size": 0,
	"current": 0,
	"records": [
		{
			"id": 0,
			"username": "",
			"tenantId": 0,
			"nickName": "",
			"idCard": "",
			"email": "",
			"mobile": "",
			"sex": "",
			"avatar": "",
			"readonly": true,
			"status": true,
			"nation": "",
			"nationName": "",
			"education": "",
			"birthday": "",
			"orgId": 0,
			"positionId": 0,
			"positionStatus": "",
			"description": "",
			"createdTime": ""
		}
	],
	"total": 0,
	"pages": 0
}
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|records||array|RegisteredClientRefResp|
|&emsp;&emsp;id|客户端ID|string||
|&emsp;&emsp;clientName|客户端名称|string||
|&emsp;&emsp;clientId|客户端ID|string||
|&emsp;&emsp;clientIdIssuedAt|客户端ID生效时间|string(date-time)||
|&emsp;&emsp;clientSecret|客户端秘钥|string||
|&emsp;&emsp;clientSecretExpiresAt|秘钥失效时间|string(date-time)||
|&emsp;&emsp;grantTypes|授权类型|array|string|
|&emsp;&emsp;redirectUris|重定向地址|string||
|&emsp;&emsp;postLogoutRedirectUris|退出后重定向地址|string||
|&emsp;&emsp;scopes|授权范围|array|string|
|&emsp;&emsp;status|状态|boolean||
|&emsp;&emsp;accessTokenTimeToLive|accessToken 有效时长(2小时) |integer(int64)||
|&emsp;&emsp;refreshTokenTimeToLive|refreshToken 有效时长(7天)|integer(int64)||
|&emsp;&emsp;authorizationCodeTimeToLive|授权码 有效时长（5分钟）|integer(int64)||
|&emsp;&emsp;deviceCodeTimeToLive|设备码 有效时长（分钟）|integer(int64)||
|total||integer(int64)|integer(int64)|
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"size": 0,
	"current": 0,
	"records": [
		{
			"id": "",
			"clientName": "",
			"clientId": "",
			"clientIdIssuedAt": "",
			"clientSecret": "",
			"clientSecretExpiresAt": "",
			"grantTypes": [],
			"redirectUris": "",
			"postLogoutRedirectUris": "",
			"scopes": [],
			"status": true,
			"accessTokenTimeToLive": 120,
			"refreshTokenTimeToLive": 10080,
			"authorizationCodeTimeToLive": 5,
			"deviceCodeTimeToLive": 5
		}
	],
	"total": 0,
	"pages": 0
}
```


## 保存应用


**接口地址**:`/authority/registered-client`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "clientName": "",
  "clientId": "",
  "clientIdIssuedAt": "",
  "clientSecret": "",
  "clientSecretExpiresAt": "",
  "grantTypes": [],
  "redirectUris": "",
  "scopes": [],
  "status": true,
  "tokenSettings": {
    "accessTokenTimeToLive": 120,
    "refreshTokenTimeToLive": 10080
  }
}
```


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


**请求示例**:


```javascript
{
  "clientName": "",
  "clientId": "",
  "clientIdIssuedAt": "",
  "clientSecret": "",
  "clientSecretExpiresAt": "",
  "grantTypes": [],
  "redirectUris": "",
  "scopes": [],
  "status": true,
  "tokenSettings": {
    "accessTokenTimeToLive": 120,
    "refreshTokenTimeToLive": 10080
  }
}
```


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


**请求示例**:


```javascript
{
  "code": "",
  "name": "",
  "type": 0,
  "status": true,
  "alias": "",
  "logo": "",
  "email": "",
  "contactPerson": "",
  "contactPhone": "",
  "industry": "",
  "provinceId": 0,
  "cityId": 0,
  "districtId": 0,
  "address": "",
  "creditCode": "",
  "legalPersonName": "",
  "description": ""
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|siteUrl|站点地址|string||
|siteTitle|站点标题|string||
|siteSubTitle|站点子标题|string||
|siteLogo|站点LOGO|string||
|dbId|DB-ID|integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"siteUrl": "",
	"siteTitle": "",
	"siteSubTitle": "",
	"siteLogo": "",
	"dbId": 0
}
```


## 配置租户


**接口地址**:`/authority/tenants/{id}/setting`


**请求方式**:`PUT`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "siteUrl": "",
  "siteTitle": "",
  "siteSubTitle": "",
  "siteLogo": "",
  "dbId": 0
}
```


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


**请求示例**:


```javascript
{
  "code": "",
  "name": "",
  "type": 0,
  "status": true,
  "alias": "",
  "logo": "",
  "email": "",
  "contactPerson": "",
  "contactPhone": "",
  "industry": "",
  "provinceId": 0,
  "cityId": 0,
  "districtId": 0,
  "address": "",
  "creditCode": "",
  "legalPersonName": "",
  "description": ""
}
```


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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|tenantId|租户ID|integer(int64)|integer(int64)|
|tenantCode|租户编码|string||
|tenantName|租户名称|string||
|dbType|数据库类型(只支持Mysql)|string||
|driverClassName|连接驱动|string||
|username|用户名|string||
|password|密码|string||
|host|HOST|string||


**响应示例**:
```javascript
[
	{
		"tenantId": 0,
		"tenantCode": "",
		"tenantName": "",
		"dbType": "",
		"driverClassName": "",
		"username": "",
		"password": "",
		"host": ""
	}
]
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|id|ID|integer(int64)|integer(int64)|
|createdBy|创建人ID|integer(int64)|integer(int64)|
|createdName|创建人名称|string||
|createdTime|创建时间|string(date-time)|string(date-time)|
|lastModifiedTime|最后修改时间|string(date-time)|string(date-time)|
|lastModifiedBy|最后修改人ID|integer(int64)|integer(int64)|
|lastModifiedName|最后修改人名称|string||
|deleted|逻辑删除|boolean||
|code|编码|string||
|name|名称|string||
|type|类型|integer(int32)|integer(int32)|
|status|状态;0=未启用;1=启用|boolean||
|alias|别名|string||
|logo|LOGO|string||
|email|邮箱|string||
|contactPerson|联系人|string||
|contactPhone|联系方式|string||
|industry|行业|string||
|provinceId|省|integer(int64)|integer(int64)|
|provinceName|省|string||
|cityId|市|integer(int64)|integer(int64)|
|cityName|市|string||
|districtId|区|integer(int64)|integer(int64)|
|districtName|区|string||
|address||string||
|creditCode|统一信用代码|string||
|legalPersonName|法人|string||
|webSite|WEB站点|string||
|description|描述|string||


**响应示例**:
```javascript
[
	{
		"id": 0,
		"createdBy": 0,
		"createdName": "",
		"createdTime": "",
		"lastModifiedTime": "",
		"lastModifiedBy": 0,
		"lastModifiedName": "",
		"deleted": true,
		"code": "",
		"name": "",
		"type": 0,
		"status": true,
		"alias": "",
		"logo": "",
		"email": "",
		"contactPerson": "",
		"contactPhone": "",
		"industry": "",
		"provinceId": 0,
		"provinceName": "",
		"cityId": 0,
		"cityName": "",
		"districtId": 0,
		"districtName": "",
		"address": "",
		"creditCode": "",
		"legalPersonName": "",
		"webSite": "",
		"description": ""
	}
]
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|records||array|TenantPageResp|
|&emsp;&emsp;id||integer(int64)||
|&emsp;&emsp;code|编码|string||
|&emsp;&emsp;name|名称|string||
|&emsp;&emsp;type|类型|integer(int32)||
|&emsp;&emsp;status|状态|boolean||
|&emsp;&emsp;alias|别名|string||
|&emsp;&emsp;logo|LOGO|string||
|&emsp;&emsp;email|邮箱|string||
|&emsp;&emsp;contactPerson|联系人|string||
|&emsp;&emsp;contactPhone|联系方式|string||
|&emsp;&emsp;industry|行业|string||
|&emsp;&emsp;provinceId|省|integer(int64)||
|&emsp;&emsp;provinceName|省|string||
|&emsp;&emsp;cityId|市|integer(int64)||
|&emsp;&emsp;cityName|市|string||
|&emsp;&emsp;districtId|区|integer(int64)||
|&emsp;&emsp;districtName|区|string||
|&emsp;&emsp;address||string||
|&emsp;&emsp;creditCode|统一信用代码|string||
|&emsp;&emsp;legalPersonName|法人|string||
|&emsp;&emsp;description|描述|string||
|&emsp;&emsp;createdName|创建人|string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|total||integer(int64)|integer(int64)|
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"size": 0,
	"current": 0,
	"records": [
		{
			"id": 0,
			"code": "",
			"name": "",
			"type": 0,
			"status": true,
			"alias": "",
			"logo": "",
			"email": "",
			"contactPerson": "",
			"contactPhone": "",
			"industry": "",
			"provinceId": 0,
			"provinceName": "",
			"cityId": 0,
			"cityName": "",
			"districtId": 0,
			"districtName": "",
			"address": "",
			"creditCode": "",
			"legalPersonName": "",
			"description": "",
			"createdName": "",
			"createdTime": ""
		}
	],
	"total": 0,
	"pages": 0
}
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


**请求示例**:


```javascript
{
  "id": 0,
  "label": "",
  "alias": "",
  "tel": "",
  "parentId": 0,
  "sequence": 0,
  "status": true,
  "description": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|orgSaveReq|组织|body|true|OrgSaveReq|OrgSaveReq|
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|id|ID|integer(int64)|integer(int64)|
|label|标题|string||
|treePath|树形结构路径|array||
|parentId|父ID|integer(int64)|integer(int64)|
|sequence|排序号|integer(int32)|integer(int32)|
|tel|电话|string||
|tenantId|租户ID|integer(int64)|integer(int64)|
|alias|简称|string||
|status|状态|boolean||
|description|描述|string||


**响应示例**:
```javascript
{
	"id": 0,
	"label": "",
	"treePath": [],
	"parentId": 0,
	"sequence": 0,
	"tel": "",
	"tenantId": 0,
	"alias": "",
	"status": true,
	"description": ""
}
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|id|ID|integer(int64)|integer(int64)|
|label|标题|string||
|treePath|树形结构路径|array||
|parentId|父ID|integer(int64)|integer(int64)|
|sequence|排序号|integer(int32)|integer(int32)|
|tel|电话|string||
|tenantId|租户ID|integer(int64)|integer(int64)|
|alias|简称|string||
|status|状态|boolean||
|description|描述|string||


**响应示例**:
```javascript
{
	"id": 0,
	"label": "",
	"treePath": [],
	"parentId": 0,
	"sequence": 0,
	"tel": "",
	"tenantId": 0,
	"alias": "",
	"status": true,
	"description": ""
}
```


## 创建组织架构


**接口地址**:`/authority/org/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "id": 0,
  "label": "",
  "alias": "",
  "tel": "",
  "parentId": 0,
  "sequence": 0,
  "status": true,
  "description": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|orgSaveReq|组织|body|true|OrgSaveReq|OrgSaveReq|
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


**请求示例**:


```javascript
{
  "orgSaveReq": {
    "id": 0,
    "label": "",
    "alias": "",
    "tel": "",
    "parentId": 0,
    "sequence": 0,
    "status": true,
    "description": ""
  },
  "userSaveReq": {
    "id": 0,
    "username": "",
    "password": "",
    "nickName": "",
    "orgId": 0,
    "positionId": 0,
    "email": "",
    "mobile": "",
    "sex": "",
    "status": true,
    "avatar": "",
    "nation": "",
    "education": "",
    "positionStatus": "",
    "description": ""
  }
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|orgWithUserSaveReq|组织附用户|body|true|OrgWithUserSaveReq|OrgWithUserSaveReq|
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|name||TreeLong_name|TreeLong_name|
|id||integer(int64)|integer(int64)|
|parentId||integer(int64)|integer(int64)|
|config||TreeNodeConfig|TreeNodeConfig|
|&emsp;&emsp;idKey||string||
|&emsp;&emsp;parentIdKey||string||
|&emsp;&emsp;weightKey||string||
|&emsp;&emsp;nameKey||string||
|&emsp;&emsp;childrenKey||string||
|&emsp;&emsp;deep||integer(int32)||
|weight||string||
|empty||boolean||


**响应示例**:
```javascript
[
	{
		"name": {
			"empty": true
		},
		"id": 0,
		"parentId": 0,
		"config": {
			"idKey": "",
			"parentIdKey": "",
			"weightKey": "",
			"nameKey": "",
			"childrenKey": "",
			"deep": 0
		},
		"weight": {},
		"empty": true
	}
]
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|records||array|I18nDataPageResp|
|&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;code|编码|string||
|&emsp;&emsp;remark|备注|string||
|&emsp;&emsp;createdName|创建人|string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;languages|语言区域|array|I18nLocaleMessage|
|&emsp;&emsp;&emsp;&emsp;id|ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdBy|创建人ID|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;createdName|创建人名称|string||
|&emsp;&emsp;&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;parentId|i18n_data.id|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;locale|语言环境|string||
|&emsp;&emsp;&emsp;&emsp;message|消息内容|string||
|total||integer(int64)|integer(int64)|
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"size": 0,
	"current": 0,
	"records": [
		{
			"id": 0,
			"code": "",
			"remark": "",
			"createdName": "",
			"createdTime": "",
			"languages": [
				{
					"id": 0,
					"createdBy": 0,
					"createdName": "",
					"createdTime": "",
					"parentId": 0,
					"locale": "",
					"message": ""
				}
			]
		}
	],
	"total": 0,
	"pages": 0
}
```


## 新增国际化 - [DONE] - [Levin]


**接口地址**:`/authority/i18n`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>新增国际化 - [DONE] - [Levin]</p>



**请求示例**:


```javascript
{
  "code": "",
  "remark": "",
  "languages": [
    {
      "locale": "",
      "message": ""
    }
  ]
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|i18nDataSaveReq|I18N国际化入参|body|true|I18nDataSaveReq|I18nDataSaveReq|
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



**请求示例**:


```javascript
{
  "code": "",
  "remark": "",
  "languages": [
    {
      "locale": "",
      "message": ""
    }
  ]
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|id||path|true|integer(int64)||
|i18nDataSaveReq|I18N国际化入参|body|true|I18nDataSaveReq|I18nDataSaveReq|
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


**请求示例**:


```javascript
{
  "email": "",
  "nickName": "",
  "mobile": "",
  "birthday": "",
  "description": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|changeUserInfoReq|修改用户基本信息|body|true|ChangeUserInfoReq|ChangeUserInfoReq|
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


**请求示例**:


```javascript
{
  "currentPassword": "",
  "newPassword": "",
  "confirmPassword": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|changePasswordReq|修改密码|body|true|ChangePasswordReq|ChangePasswordReq|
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


**请求示例**:


```javascript
{
  "username": "",
  "originalPassword": "",
  "password": "",
  "confirmPassword": ""
}
```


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



**请求示例**:


```javascript
{
  "tenantCode": "0000",
  "username": "admin",
  "password": 123456,
  "loginType": "password",
  "vcCode": 123456,
  "vcToken": "dd13ec84e4005c04f417ecf8bd7df7171745203733",
  "clientId": "pc-web",
  "clientSecret": "pc-web"
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|loginReq|登录类|body|true|LoginReq|LoginReq|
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|accessToken|访问令牌|string||
|tokenType|Token 类型|string||
|refreshToken|刷新令牌|string||
|clientId|客户端ID|string||
|expiresIn|访问令牌失效时间|integer(int64)|integer(int64)|
|refreshExpireIn|刷新令牌失效时间|integer(int64)|integer(int64)|
|scope|scope|array||
|openId|openId|string||


**响应示例**:
```javascript
{
	"accessToken": "",
	"tokenType": "",
	"refreshToken": "",
	"clientId": "",
	"expiresIn": 0,
	"refreshExpireIn": 0,
	"scope": [],
	"openId": ""
}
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|size||integer(int64)|integer(int64)|
|current||integer(int64)|integer(int64)|
|records||array|array|
|total||integer(int64)|integer(int64)|
|pages||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"size": 0,
	"current": 0,
	"records": [],
	"total": 0,
	"pages": 0
}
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|pwdStrength|密码强度,数字:NUMERIC 英文字母:ALPHABETIC 特殊字符：SPECIAL_CHAR|array||
|pwdMinLength|密码最小长度|integer(int32)|integer(int32)|
|pwdReuseInterval|相同密码重复使用间隔，单位：天|integer(int32)|integer(int32)|
|pwdResetInterval|密码重置时间间隔，单位：天|integer(int32)|integer(int32)|


**响应示例**:
```javascript
{
	"pwdStrength": [],
	"pwdMinLength": 0,
	"pwdReuseInterval": 0,
	"pwdResetInterval": 0
}
```


## 设置密码策略


**接口地址**:`/authority/token/pwd/policy`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>设置密码策略</p>



**请求示例**:


```javascript
{
  "pwdStrength": [],
  "pwdMinLength": 0,
  "pwdReuseInterval": 0,
  "pwdResetInterval": 0
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|passwordPolicyReq|设置密码策略|body|true|PasswordPolicyReq|PasswordPolicyReq|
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


**请求示例**:


```javascript
{
  "userId": 0,
  "newPassword": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|resetPasswordReq|重置密码|body|true|ResetPasswordReq|ResetPasswordReq|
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


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|userId|用户ID|integer(int64)|integer(int64)|
|email|邮箱|string||
|mobile|手机号|string||
|tenantId|租户ID|integer(int64)|integer(int64)|
|tenantCode|租户编码|string||
|tenantName|租户名称|string||
|nickName|昵称|string||
|username|用户名|string||
|avatar|头像|string||
|enabled|启用状态|boolean||
|description|描述信息|string||
|birthday|生日|string(date)|string(date)|
|orgId|机构ID|integer(int64)|integer(int64)|
|loginLog|登录日志|object||
|funcPermissions|功能权限（资源码）|array||
|roles|功能权限（角色编码）|array||
|dataPermission|数据权限(可视范围)|DataPermission|DataPermission|
|&emsp;&emsp;scopeType|可用值:50,40,30,20,10,0|integer(int32)||
|&emsp;&emsp;dataPermissionMap||object||


**响应示例**:
```javascript
{
	"userId": 0,
	"email": "",
	"mobile": "",
	"tenantId": 0,
	"tenantCode": "",
	"tenantName": "",
	"nickName": "",
	"username": "",
	"avatar": "",
	"enabled": true,
	"description": "",
	"birthday": "",
	"orgId": 0,
	"loginLog": {},
	"funcPermissions": [],
	"roles": [],
	"dataPermission": {
		"scopeType": 0,
		"dataPermissionMap": {}
	}
}
```