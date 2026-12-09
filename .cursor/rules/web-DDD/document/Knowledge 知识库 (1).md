# OpenAPI definition


**简介**:OpenAPI definition


**HOST**:http://192.168.1.100:9100


**联系人**:


**Version**:v0


**接口路径**:/knowledge/v3/api-docs?group=default


[TOC]






# 知识库


## 入库


**接口地址**:`/knowledge/knowledge/insert`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "name": "",
  "categoryName": "",
  "fileUrl": "",
  "storagePath": "",
  "originFileName": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|knowledgeInsertCmd|KnowledgeInsertCmd|body|true|KnowledgeInsertCmd|KnowledgeInsertCmd|
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;categoryName|分类名称||true|string||
|&emsp;&emsp;fileUrl|文件地址||true|string||
|&emsp;&emsp;storagePath|文件存储路径（用于后端读取文件，可不传，默认等于 fileUrl）||true|string||
|&emsp;&emsp;originFileName|原始文件名（带扩展名）||true|string||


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


## 编辑


**接口地址**:`/knowledge/knowledge/modify`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "name": "",
  "categoryName": "",
  "fileUrl": "",
  "storagePath": "",
  "originFileName": "",
  "id": 0
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|knowledgeModifyCmd|KnowledgeModifyCmd|body|true|KnowledgeModifyCmd|KnowledgeModifyCmd|
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;categoryName|分类名称||true|string||
|&emsp;&emsp;fileUrl|文件地址||true|string||
|&emsp;&emsp;storagePath|文件存储路径（用于后端读取文件，可不传，默认等于 fileUrl）||true|string||
|&emsp;&emsp;originFileName|原始文件名（带扩展名）||true|string||
|&emsp;&emsp;id|知识库id||true|integer(int64)||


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


## 分页查询知识库


**接口地址**:`/knowledge/knowledge/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|arg0||query|true|KnowledgePageQry|KnowledgePageQry|
|&emsp;&emsp;pageSize|||false|integer(int32)||
|&emsp;&emsp;pageIndex|||false|integer(int32)||
|&emsp;&emsp;orderBy|||false|string||
|&emsp;&emsp;orderDirection|||false|string||
|&emsp;&emsp;groupBy|||false|string||
|&emsp;&emsp;needTotalCount|||false|boolean||
|&emsp;&emsp;name|名称||false|string||
|&emsp;&emsp;categoryName|分类名称（模糊查询）||false|string||
|&emsp;&emsp;offset|||false|integer(int32)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|PageResultKnowledgeCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data||array|KnowledgeCO|
|&emsp;&emsp;extValues||object||
|&emsp;&emsp;id|主键id|integer(int64)||
|&emsp;&emsp;name|名称|string||
|&emsp;&emsp;categoryName|分类名称|string||
|&emsp;&emsp;fileUrl|文件url|string||
|&emsp;&emsp;status|状态|string||
|&emsp;&emsp;statusName|状态名称|string||
|&emsp;&emsp;submitTime|提交时间|string(date-time)||
|&emsp;&emsp;submitter||UserCO|UserCO|
|&emsp;&emsp;&emsp;&emsp;id||integer(int64)||
|&emsp;&emsp;&emsp;&emsp;nickName||string||
|totalCount||integer(int64)|integer(int64)|
|pageSize||integer(int64)|integer(int64)|
|pageIndex||integer(int64)|integer(int64)|
|empty||boolean||
|notEmpty||boolean||
|totalPages||integer(int64)|integer(int64)|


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
			"id": 0,
			"name": "",
			"categoryName": "",
			"fileUrl": "",
			"status": "",
			"statusName": "",
			"submitTime": "",
			"submitter": {
				"id": 0,
				"nickName": ""
			}
		}
	],
	"totalCount": 0,
	"pageSize": 0,
	"pageIndex": 0,
	"empty": true,
	"notEmpty": true,
	"totalPages": 0
}
```


## 删除


**接口地址**:`/knowledge/knowledge/remove`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "id": 0
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|knowledgeRemoveCmd|KnowledgeRemoveCmd|body|true|KnowledgeRemoveCmd|KnowledgeRemoveCmd|
|&emsp;&emsp;id|知识库id||true|integer(int64)||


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


## 文件上载


**接口地址**:`/knowledge/knowledge/upload`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,multipart/form-data`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|file||query|true|file||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|ResultCommonUploadCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data||CommonUploadCO|CommonUploadCO|
|&emsp;&emsp;fileUrl|文件url|string||


**响应示例**:
```javascript
{
	"successful": true,
	"code": 0,
	"message": "",
	"timestamp": 0,
	"data": {
		"fileUrl": ""
	}
}
```