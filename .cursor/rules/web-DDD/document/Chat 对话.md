# OpenAPI definition


**简介**:OpenAPI definition


**HOST**:http://192.168.1.100:9100


**联系人**:


**Version**:v0


**接口路径**:/chat/v3/api-docs?group=default


[TOC]






# 聊天会话


## 新增会话


**接口地址**:`/chat/chat/session/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "conversationId": "",
  "name": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|chatSessionInsertCmd|ChatSessionInsertCmd|body|true|ChatSessionInsertCmd|ChatSessionInsertCmd|
|&emsp;&emsp;conversationId|会话id||true|string||
|&emsp;&emsp;name|会话名称||true|string||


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


## 分页查询会话


**接口地址**:`/chat/chat/session/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|arg0||query|true|ChatSessionPageQry|ChatSessionPageQry|
|&emsp;&emsp;pageSize|||false|integer(int32)||
|&emsp;&emsp;pageIndex|||false|integer(int32)||
|&emsp;&emsp;orderBy|||false|string||
|&emsp;&emsp;orderDirection|||false|string||
|&emsp;&emsp;groupBy|||false|string||
|&emsp;&emsp;needTotalCount|||false|boolean||
|&emsp;&emsp;keyword|关键字检索||false|string||
|&emsp;&emsp;offset|||false|integer(int32)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|PageResultChatSessionCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data||array|ChatSessionCO|
|&emsp;&emsp;extValues||object||
|&emsp;&emsp;conversationId|会话id|string||
|&emsp;&emsp;name|会话名称|string||
|&emsp;&emsp;owner||UserCO|UserCO|
|&emsp;&emsp;&emsp;&emsp;id||integer(int64)||
|&emsp;&emsp;&emsp;&emsp;nickName||string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|totalCount||integer(int64)|integer(int64)|
|pageSize||integer(int64)|integer(int64)|
|pageIndex||integer(int64)|integer(int64)|
|empty||boolean||
|totalPages||integer(int64)|integer(int64)|
|notEmpty||boolean||


**响应示例**:
```javascript
{
	"successful": true,
	"code": 0,
	"message": "",
	"timestamp": 0,
	"data": [
		{
			"extValues": {},
			"conversationId": "",
			"name": "",
			"owner": {
				"id": 0,
				"nickName": ""
			},
			"createdTime": ""
		}
	],
	"totalCount": 0,
	"pageSize": 0,
	"pageIndex": 0,
	"empty": true,
	"totalPages": 0,
	"notEmpty": true
}
```


## 删除会话


**接口地址**:`/chat/chat/session/remove`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "conversationId": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|chatSessionRemoveCmd|ChatSessionRemoveCmd|body|true|ChatSessionRemoveCmd|ChatSessionRemoveCmd|
|&emsp;&emsp;conversationId|会话id||true|string||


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