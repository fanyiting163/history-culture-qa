# OpenAPI definition


**简介**:OpenAPI definition


**HOST**:http://192.168.1.100:9100


**联系人**:


**Version**:v0


**接口路径**:/solution/v3/api-docs?group=default


[TOC]






# 解决方案


## 方案人工审核同意（并行审核，全员完成后确定终态）


**接口地址**:`/solution/solution/audit/agree`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "solutionId": 0,
  "remark": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|solutionAuditAgreeCmd|SolutionAuditAgreeCmd|body|true|SolutionAuditAgreeCmd|SolutionAuditAgreeCmd|
|&emsp;&emsp;solutionId|方案id||true|integer(int64)||
|&emsp;&emsp;remark|审核意见，可选||false|string||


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


## 修改AI审核结果


**接口地址**:`/solution/solution/audit/ai/result/modify`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "solutionId": 0,
  "result": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|solutionAuditAIResultModifyCmd|SolutionAuditAIResultModifyCmd|body|true|SolutionAuditAIResultModifyCmd|SolutionAuditAIResultModifyCmd|
|&emsp;&emsp;solutionId|方案id||true|integer(int64)||
|&emsp;&emsp;result|AI审核内容||false|string||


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


## 发起AI审核任务


**接口地址**:`/solution/solution/audit/by/ai/start`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "solutionId": 0,
  "modelId": 0
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|solutionSubmitAuditByAICmd|SolutionSubmitAuditByAICmd|body|true|SolutionSubmitAuditByAICmd|SolutionSubmitAuditByAICmd|
|&emsp;&emsp;solutionId|方案id||true|integer(int64)||
|&emsp;&emsp;modelId|审核模板id||true|integer(int64)||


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


## 方案人工审核驳回（并行审核，全员完成后确定终态）


**接口地址**:`/solution/solution/audit/reject`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "solutionId": 0,
  "remark": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|solutionAuditRejectCmd|SolutionAuditRejectCmd|body|true|SolutionAuditRejectCmd|SolutionAuditRejectCmd|
|&emsp;&emsp;solutionId|方案id||true|integer(int64)||
|&emsp;&emsp;remark|驳回原因，必填||true|string||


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


## 查询方案正文历史版本（按内容版本号倒序）


**接口地址**:`/solution/solution/content/history/{solutionId}`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|solutionId||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|ResultListSolutionContentHistoryCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data|返回数据|array|SolutionContentHistoryCO|
|&emsp;&emsp;extValues||object||
|&emsp;&emsp;id|历史记录主键|integer(int64)||
|&emsp;&emsp;solutionId|方案主键|integer(int64)||
|&emsp;&emsp;contentVersion|该条记录对应的方案内容版本号（修改前的版本）|number(double)||
|&emsp;&emsp;content|该版本下的正文快照|string||
|&emsp;&emsp;savedAt|快照保存时间|string(date-time)||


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
			"solutionId": 0,
			"contentVersion": 0,
			"content": "",
			"savedAt": ""
		}
	]
}
```


## 新增AI生成方案


**接口地址**:`/solution/solution/create/by/ai`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "name": "",
  "categoryId": [],
  "moduleId": 0,
  "startDate": "",
  "endDate": "",
  "description": "",
  "location": "",
  "fileList": [
    {
      "originFileName": "",
      "fileUrl": ""
    }
  ],
  "targetSorts": []
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|solutionInsertByAiCmd|SolutionInsertByAiCmd|body|true|SolutionInsertByAiCmd|SolutionInsertByAiCmd|
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;categoryId|分类id||true|array|integer(int64)|
|&emsp;&emsp;moduleId|模板/模块id||true|integer(int64)||
|&emsp;&emsp;startDate|工期开始||true|string(date)||
|&emsp;&emsp;endDate|工期结束||true|string(date)||
|&emsp;&emsp;description|施工简介||true|string||
|&emsp;&emsp;location|施工地点||true|string||
|&emsp;&emsp;fileList|撰写背景文档列表，如投标文件、需求说明等||false|array|SolutionAiFile|
|&emsp;&emsp;&emsp;&emsp;originFileName|原始文件名（带扩展名）||true|string||
|&emsp;&emsp;&emsp;&emsp;fileUrl|文件地址||true|string||
|&emsp;&emsp;targetSorts|指定生成章节 sort；为空表示生成全部章节||false|array|string|


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|ResultSolutionAiCreateResultCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data||SolutionAiCreateResultCO|SolutionAiCreateResultCO|
|&emsp;&emsp;solutionId|方案ID|integer(int64)||
|&emsp;&emsp;taskId|AI撰写任务ID|integer(int64)||


**响应示例**:
```javascript
{
	"successful": true,
	"code": 0,
	"message": "",
	"timestamp": 0,
	"data": {
		"solutionId": 0,
		"taskId": 0
	}
}
```


## 新增文件方案


**接口地址**:`/solution/solution/create/by/file`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "name": "",
  "categoryId": [],
  "fileUrl": "",
  "approvers": [
    {
      "userId": 0,
      "nickName": ""
    }
  ]
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|solutionInsertByFileCmd|SolutionInsertByFileCmd|body|true|SolutionInsertByFileCmd|SolutionInsertByFileCmd|
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;categoryId|分类id||true|array|integer(int64)|
|&emsp;&emsp;fileUrl|已上传方案的存储地址或访问 URL；与 AI 正文方案互斥，创建文件类方案时必填||false|string||
|&emsp;&emsp;approvers|人工审核人列表，须全员完成审核；无先后顺序，全员通过后方案通过，全员完成且有人驳回则方案驳回||true|array|SolutionAuditApproverCmd|
|&emsp;&emsp;&emsp;&emsp;userId|审核人用户id||true|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;nickName|审核人展示名称，可选||false|string||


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


## 根据方案 id 将正文 Markdown 导出为 Word 文档


**接口地址**:`/solution/solution/export/word/{id}`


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


## 将 Markdown 文本导出为 Word 文档


**接口地址**:`/solution/solution/export/word/by/markdown`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "markdown": "",
  "fileName": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|solutionMarkdownExportWordCmd|SolutionMarkdownExportWordCmd|body|true|SolutionMarkdownExportWordCmd|SolutionMarkdownExportWordCmd|
|&emsp;&emsp;markdown|Markdown 文本内容||true|string||
|&emsp;&emsp;fileName|导出文件名，不传时默认「方案」||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK||


**响应参数**:


暂无


**响应示例**:
```javascript

```


## 查询方案详情


**接口地址**:`/solution/solution/get/{id}`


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
|200|OK|ResultSolutionDetailCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data||SolutionDetailCO|SolutionDetailCO|
|&emsp;&emsp;extValues||object||
|&emsp;&emsp;id|主键id|integer(int64)||
|&emsp;&emsp;name|名称|string||
|&emsp;&emsp;categoryId|分类id|array|integer(int64)|
|&emsp;&emsp;categoryName|分类名称|string||
|&emsp;&emsp;moduleId|模板/模块id|integer(int64)||
|&emsp;&emsp;moduleName|模块名称|string||
|&emsp;&emsp;startDate|工期开始|string(date)||
|&emsp;&emsp;endDate|工期结束|string(date)||
|&emsp;&emsp;description|施工简介|string||
|&emsp;&emsp;location|施工地点|string||
|&emsp;&emsp;version|方案正文内容版本号；初始为 1.0，每次成功修改正文后自动 +0.1（保留一位小数）|number(double)||
|&emsp;&emsp;content|方案正文；AI 生成时有值，仅文件来源且未编辑正文时通常为空|string||
|&emsp;&emsp;fileUrl|方案来源文件地址或存储路径；由文件创建时有值，AI 生成时为空|string||
|&emsp;&emsp;createdBy|创建人id|integer(int64)||
|&emsp;&emsp;createdName|创建人名称|string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;status|状态|string||
|&emsp;&emsp;statusName|状态名称|string||
|&emsp;&emsp;aiGenerate|是否AI生成|boolean||
|&emsp;&emsp;manualAudit||SolutionManualAuditCO|SolutionManualAuditCO|
|&emsp;&emsp;&emsp;&emsp;toAuditUsers|须参与审核的人员|array|UserCO|
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;id||integer(int64)||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;nickName||string||
|&emsp;&emsp;&emsp;&emsp;auditState|审核状态编码|string||
|&emsp;&emsp;&emsp;&emsp;auditStateName|审核状态名称|string||
|&emsp;&emsp;&emsp;&emsp;decisions|已产生的审核记录（同意/驳回）|array|SolutionAuditDecisionCO|
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;auditor||UserCO|UserCO|
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;id||integer(int64)||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;nickName||string||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;decision|审核结论：AGREE 同意 / REJECT 驳回|string||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;decisionName|结论说明|string||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;resultByAI|AI审核结果|string||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;remark|审核意见|string||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;time|审核时间|string(date-time)||
|&emsp;&emsp;logList|日志|array|SolutionLogCO|
|&emsp;&emsp;&emsp;&emsp;time|时间|string(date-time)||
|&emsp;&emsp;&emsp;&emsp;operator||UserCO|UserCO|
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;id||integer(int64)||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;nickName||string||
|&emsp;&emsp;&emsp;&emsp;operation|操作说明|string||
|&emsp;&emsp;writingTaskId|AI撰写任务ID|integer(int64)||
|&emsp;&emsp;writingCurrentSort|AI撰写当前章节排序|string||
|&emsp;&emsp;writingCurrentTitle|AI撰写当前章节标题|string||
|&emsp;&emsp;writingStage|AI撰写当前阶段|string||
|&emsp;&emsp;writingStageName|AI撰写当前阶段名称|string||
|&emsp;&emsp;writingErrorMessage|AI撰写错误信息|string||
|&emsp;&emsp;writingTotalCount|AI撰写章节总数|integer(int32)||
|&emsp;&emsp;writingCompletedCount|AI撰写已完成章节数|integer(int32)||
|&emsp;&emsp;writingFailedCount|AI撰写失败章节数|integer(int32)||


**响应示例**:
```javascript
{
	"successful": true,
	"code": 0,
	"message": "",
	"timestamp": 0,
	"data": {
		"extValues": {},
		"id": 0,
		"name": "",
		"categoryId": [],
		"categoryName": "",
		"moduleId": 0,
		"moduleName": "",
		"startDate": "",
		"endDate": "",
		"description": "",
		"location": "",
		"version": 0,
		"content": "",
		"fileUrl": "",
		"createdBy": 0,
		"createdName": "",
		"createdTime": "",
		"status": "",
		"statusName": "",
		"aiGenerate": true,
		"manualAudit": {
			"toAuditUsers": [
				{
					"id": 0,
					"nickName": ""
				}
			],
			"auditState": "",
			"auditStateName": "",
			"decisions": [
				{
					"auditor": {
						"id": 0,
						"nickName": ""
					},
					"decision": "",
					"decisionName": "",
					"resultByAI": "",
					"remark": "",
					"time": ""
				}
			]
		},
		"logList": [
			{
				"time": "",
				"operator": {
					"id": 0,
					"nickName": ""
				},
				"operation": ""
			}
		],
		"writingTaskId": 0,
		"writingCurrentSort": "",
		"writingCurrentTitle": "",
		"writingStage": "",
		"writingStageName": "",
		"writingErrorMessage": "",
		"writingTotalCount": 0,
		"writingCompletedCount": 0,
		"writingFailedCount": 0
	}
}
```


## 修改方案内容


**接口地址**:`/solution/solution/modify/content`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "id": 0,
  "content": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|solutionModifyContentByFileCmd|SolutionModifyContentByFileCmd|body|true|SolutionModifyContentByFileCmd|SolutionModifyContentByFileCmd|
|&emsp;&emsp;id|方案id||true|integer(int64)||
|&emsp;&emsp;content|方案内容||true|string||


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


## 分页查询已提交审核的方案


**接口地址**:`/solution/solution/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|arg0||query|true|SolutionSubmitPageQry|SolutionSubmitPageQry|
|&emsp;&emsp;pageSize|||false|integer(int32)||
|&emsp;&emsp;pageIndex|||false|integer(int32)||
|&emsp;&emsp;orderBy|||false|string||
|&emsp;&emsp;orderDirection|||false|string||
|&emsp;&emsp;groupBy|||false|string||
|&emsp;&emsp;needTotalCount|||false|boolean||
|&emsp;&emsp;keyword|关键字（名称模糊）||false|string||
|&emsp;&emsp;categoryId|分类id||false|integer(int64)||
|&emsp;&emsp;moduleId|模块id||false|integer(int64)||
|&emsp;&emsp;status|状态||false|string||
|&emsp;&emsp;offset|||false|integer(int32)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|PageResultSolutionCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data||array|SolutionCO|
|&emsp;&emsp;extValues||object||
|&emsp;&emsp;id|主键id|integer(int64)||
|&emsp;&emsp;name|名称|string||
|&emsp;&emsp;categoryId|分类id|array|integer(int64)|
|&emsp;&emsp;categoryName|分类名称|string||
|&emsp;&emsp;moduleId|模板/模块id|integer(int64)||
|&emsp;&emsp;moduleName|模块名称|string||
|&emsp;&emsp;startDate|工期开始|string(date)||
|&emsp;&emsp;endDate|工期结束|string(date)||
|&emsp;&emsp;description|施工简介|string||
|&emsp;&emsp;location|施工地点|string||
|&emsp;&emsp;version|方案正文内容版本号；每次成功修改正文后 +0.1|number(double)||
|&emsp;&emsp;fileUrl|方案来源文件地址；文件导入类方案可能有值，AI 正文类方案通常为空|string||
|&emsp;&emsp;creator||UserCO|UserCO|
|&emsp;&emsp;&emsp;&emsp;id||integer(int64)||
|&emsp;&emsp;&emsp;&emsp;nickName||string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;status|状态|string||
|&emsp;&emsp;statusName|状态名称|string||
|&emsp;&emsp;aiGenerate|是否AI生成|boolean||
|&emsp;&emsp;manualAudits|人工审核摘要（按节点与审核人展开）|array|SolutionManualAuditSummaryCO|
|&emsp;&emsp;&emsp;&emsp;auditor||UserCO|UserCO|
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;id||integer(int64)||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;nickName||string||
|&emsp;&emsp;&emsp;&emsp;status|审核结果编码：0待审核、1驳回、2通过|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;statusName|审核结果：待审核、驳回、通过|string||
|&emsp;&emsp;chapterCount|章节数|integer(int32)||
|&emsp;&emsp;generatedCount|生成数|integer(int32)||
|&emsp;&emsp;writingTaskId|AI撰写任务ID|integer(int64)||
|&emsp;&emsp;writingCurrentSort|AI撰写当前章节排序|string||
|&emsp;&emsp;writingCurrentTitle|AI撰写当前章节标题|string||
|&emsp;&emsp;writingStage|AI撰写当前阶段|string||
|&emsp;&emsp;writingStageName|AI撰写当前阶段名称|string||
|&emsp;&emsp;writingErrorMessage|AI撰写错误信息|string||
|&emsp;&emsp;writingTotalCount|AI撰写章节总数|integer(int32)||
|&emsp;&emsp;writingCompletedCount|AI撰写已完成章节数|integer(int32)||
|&emsp;&emsp;writingFailedCount|AI撰写失败章节数|integer(int32)||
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
			"categoryId": [],
			"categoryName": "",
			"moduleId": 0,
			"moduleName": "",
			"startDate": "",
			"endDate": "",
			"description": "",
			"location": "",
			"version": 0,
			"fileUrl": "",
			"creator": {
				"id": 0,
				"nickName": ""
			},
			"createdTime": "",
			"status": "",
			"statusName": "",
			"aiGenerate": true,
			"manualAudits": [
				{
					"auditor": {
						"id": 0,
						"nickName": ""
					},
					"status": 0,
					"statusName": ""
				}
			],
			"chapterCount": 0,
			"generatedCount": 0,
			"writingTaskId": 0,
			"writingCurrentSort": "",
			"writingCurrentTitle": "",
			"writingStage": "",
			"writingStageName": "",
			"writingErrorMessage": "",
			"writingTotalCount": 0,
			"writingCompletedCount": 0,
			"writingFailedCount": 0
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


## 分页查询AI生成的方案


**接口地址**:`/solution/solution/page/ai`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|arg0||query|true|SolutionAiPageQry|SolutionAiPageQry|
|&emsp;&emsp;pageSize|||false|integer(int32)||
|&emsp;&emsp;pageIndex|||false|integer(int32)||
|&emsp;&emsp;orderBy|||false|string||
|&emsp;&emsp;orderDirection|||false|string||
|&emsp;&emsp;groupBy|||false|string||
|&emsp;&emsp;needTotalCount|||false|boolean||
|&emsp;&emsp;keyword|关键字（名称模糊）||false|string||
|&emsp;&emsp;categoryId|分类id||false|integer(int64)||
|&emsp;&emsp;moduleId|模块id||false|integer(int64)||
|&emsp;&emsp;status|状态||false|string||
|&emsp;&emsp;offset|||false|integer(int32)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|PageResultSolutionCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data||array|SolutionCO|
|&emsp;&emsp;extValues||object||
|&emsp;&emsp;id|主键id|integer(int64)||
|&emsp;&emsp;name|名称|string||
|&emsp;&emsp;categoryId|分类id|array|integer(int64)|
|&emsp;&emsp;categoryName|分类名称|string||
|&emsp;&emsp;moduleId|模板/模块id|integer(int64)||
|&emsp;&emsp;moduleName|模块名称|string||
|&emsp;&emsp;startDate|工期开始|string(date)||
|&emsp;&emsp;endDate|工期结束|string(date)||
|&emsp;&emsp;description|施工简介|string||
|&emsp;&emsp;location|施工地点|string||
|&emsp;&emsp;version|方案正文内容版本号；每次成功修改正文后 +0.1|number(double)||
|&emsp;&emsp;fileUrl|方案来源文件地址；文件导入类方案可能有值，AI 正文类方案通常为空|string||
|&emsp;&emsp;creator||UserCO|UserCO|
|&emsp;&emsp;&emsp;&emsp;id||integer(int64)||
|&emsp;&emsp;&emsp;&emsp;nickName||string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
|&emsp;&emsp;status|状态|string||
|&emsp;&emsp;statusName|状态名称|string||
|&emsp;&emsp;aiGenerate|是否AI生成|boolean||
|&emsp;&emsp;manualAudits|人工审核摘要（按节点与审核人展开）|array|SolutionManualAuditSummaryCO|
|&emsp;&emsp;&emsp;&emsp;auditor||UserCO|UserCO|
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;id||integer(int64)||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;nickName||string||
|&emsp;&emsp;&emsp;&emsp;status|审核结果编码：0待审核、1驳回、2通过|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;statusName|审核结果：待审核、驳回、通过|string||
|&emsp;&emsp;chapterCount|章节数|integer(int32)||
|&emsp;&emsp;generatedCount|生成数|integer(int32)||
|&emsp;&emsp;writingTaskId|AI撰写任务ID|integer(int64)||
|&emsp;&emsp;writingCurrentSort|AI撰写当前章节排序|string||
|&emsp;&emsp;writingCurrentTitle|AI撰写当前章节标题|string||
|&emsp;&emsp;writingStage|AI撰写当前阶段|string||
|&emsp;&emsp;writingStageName|AI撰写当前阶段名称|string||
|&emsp;&emsp;writingErrorMessage|AI撰写错误信息|string||
|&emsp;&emsp;writingTotalCount|AI撰写章节总数|integer(int32)||
|&emsp;&emsp;writingCompletedCount|AI撰写已完成章节数|integer(int32)||
|&emsp;&emsp;writingFailedCount|AI撰写失败章节数|integer(int32)||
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
			"categoryId": [],
			"categoryName": "",
			"moduleId": 0,
			"moduleName": "",
			"startDate": "",
			"endDate": "",
			"description": "",
			"location": "",
			"version": 0,
			"fileUrl": "",
			"creator": {
				"id": 0,
				"nickName": ""
			},
			"createdTime": "",
			"status": "",
			"statusName": "",
			"aiGenerate": true,
			"manualAudits": [
				{
					"auditor": {
						"id": 0,
						"nickName": ""
					},
					"status": 0,
					"statusName": ""
				}
			],
			"chapterCount": 0,
			"generatedCount": 0,
			"writingTaskId": 0,
			"writingCurrentSort": "",
			"writingCurrentTitle": "",
			"writingStage": "",
			"writingStageName": "",
			"writingErrorMessage": "",
			"writingTotalCount": 0,
			"writingCompletedCount": 0,
			"writingFailedCount": 0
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


## 删除方案


**接口地址**:`/solution/solution/remove`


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
|solutionRemoveCmd|SolutionRemoveCmd|body|true|SolutionRemoveCmd|SolutionRemoveCmd|
|&emsp;&emsp;id|方案id||true|integer(int64)||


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


## 基于方案重写-续写指定章节


**接口地址**:`/solution/solution/writing/rewrite/{solutionId}`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "name": "",
  "categoryId": [],
  "moduleId": 0,
  "startDate": "",
  "endDate": "",
  "description": "",
  "location": "",
  "fileList": [
    {
      "originFileName": "",
      "fileUrl": ""
    }
  ],
  "targetSorts": []
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|solutionId||path|true|integer(int64)||
|solutionRewriteByAiCmd|SolutionRewriteByAiCmd|body|true|SolutionRewriteByAiCmd|SolutionRewriteByAiCmd|
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;categoryId|分类id||true|array|integer(int64)|
|&emsp;&emsp;moduleId|模板/模块id||true|integer(int64)||
|&emsp;&emsp;startDate|工期开始||true|string(date)||
|&emsp;&emsp;endDate|工期结束||true|string(date)||
|&emsp;&emsp;description|施工简介||true|string||
|&emsp;&emsp;location|施工地点||true|string||
|&emsp;&emsp;fileList|撰写背景文档列表，如投标文件、需求说明等||false|array|SolutionAiFile|
|&emsp;&emsp;&emsp;&emsp;originFileName|原始文件名（带扩展名）||true|string||
|&emsp;&emsp;&emsp;&emsp;fileUrl|文件地址||true|string||
|&emsp;&emsp;targetSorts|指定重写/续写章节 sort；为空表示重写全部章节||false|array|string|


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


## 取消AI方案撰写任务


**接口地址**:`/solution/solution/writing/task/cancel/{taskId}`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|taskId||path|true|integer(int64)||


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


# 解决方案分类


## 新增分类


**接口地址**:`/solution/category/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "code": "",
  "name": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|categoryInsertCmd|CategoryInsertCmd|body|true|CategoryInsertCmd|CategoryInsertCmd|
|&emsp;&emsp;code|编码，只允许英文字母、数字及下划线，且以字母开头||true|string||
|&emsp;&emsp;name|名称||true|string||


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


## 修改分类


**接口地址**:`/solution/category/modify`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "code": "",
  "name": "",
  "id": 0
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|categoryModifyCmd|CategoryModifyCmd|body|true|CategoryModifyCmd|CategoryModifyCmd|
|&emsp;&emsp;code|编码，只允许英文字母、数字及下划线，且以字母开头||true|string||
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;id|分类id||true|integer(int64)||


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


## 分页查询分类


**接口地址**:`/solution/category/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|arg0||query|true|CategoryPageQry|CategoryPageQry|
|&emsp;&emsp;pageSize|||false|integer(int32)||
|&emsp;&emsp;pageIndex|||false|integer(int32)||
|&emsp;&emsp;orderBy|||false|string||
|&emsp;&emsp;orderDirection|||false|string||
|&emsp;&emsp;groupBy|||false|string||
|&emsp;&emsp;needTotalCount|||false|boolean||
|&emsp;&emsp;keyword|关键字（编码、名称模糊查询）||false|string||
|&emsp;&emsp;offset|||false|integer(int32)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|PageResultCategoryCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data||array|CategoryCO|
|&emsp;&emsp;extValues||object||
|&emsp;&emsp;id|主键id|integer(int64)||
|&emsp;&emsp;code|编码，只允许英文|string||
|&emsp;&emsp;name|名称|string||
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
			"code": "",
			"name": ""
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


## 删除分类


**接口地址**:`/solution/category/remove`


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
|categoryRemoveCmd|CategoryRemoveCmd|body|true|CategoryRemoveCmd|CategoryRemoveCmd|
|&emsp;&emsp;id|分类id||true|integer(int64)||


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


# 解决方案模版


## 根据模版id查询章节详情


**接口地址**:`/solution/module/chapter/{moduleId}`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|moduleId||path|true|integer(int64)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|ResultListModuleChapterCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data|返回数据|array|ModuleChapterCO|
|&emsp;&emsp;extValues||object||
|&emsp;&emsp;id|章节id|integer(int64)||
|&emsp;&emsp;sort|章节排序，同级 level 下不重复|integer(int32)||
|&emsp;&emsp;sortOrder|全局顺序号，保存时自动生成|integer(int32)||
|&emsp;&emsp;code|章节编码|string||
|&emsp;&emsp;content||ModuleChapterContentCO|ModuleChapterContentCO|
|&emsp;&emsp;&emsp;&emsp;extValues||object||
|&emsp;&emsp;&emsp;&emsp;level|标题层级，从 0 起|integer(int32)||
|&emsp;&emsp;&emsp;&emsp;sort|标题排序，同级 level 下不重复|integer(int32)||
|&emsp;&emsp;&emsp;&emsp;sortOrder|全局顺序号，保存时自动生成|integer(int32)||
|&emsp;&emsp;&emsp;&emsp;tag|标题标签，如 h1、h2|string||
|&emsp;&emsp;&emsp;&emsp;title|章节标题|string||
|&emsp;&emsp;&emsp;&emsp;positiveRule|正向撰写规则（应写什么）|string||
|&emsp;&emsp;&emsp;&emsp;negativeRule|反向撰写规则（不要写什么）|string||
|&emsp;&emsp;&emsp;&emsp;fileName|关联参考文件名列表|array|string|
|&emsp;&emsp;&emsp;&emsp;ignorePositiveRule|是否不输出正文|boolean||
|&emsp;&emsp;&emsp;&emsp;children|子节点|array|ModuleChapterContentCO|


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
			"sort": 0,
			"sortOrder": 0,
			"code": "",
			"content": {
				"extValues": {},
				"level": 0,
				"sort": 0,
				"sortOrder": 0,
				"tag": "",
				"title": "",
				"positiveRule": "",
				"negativeRule": "",
				"fileName": [],
				"ignorePositiveRule": true,
				"children": [
					{
						"extValues": {},
						"level": 0,
						"sort": 0,
						"sortOrder": 0,
						"tag": "",
						"title": "",
						"positiveRule": "",
						"negativeRule": "",
						"fileName": [],
						"ignorePositiveRule": true,
						"children": [
							{}
						]
					}
				]
			}
		}
	]
}
```


## 复制模版


**接口地址**:`/solution/module/copy`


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
|moduleCopyCmd|ModuleCopyCmd|body|true|ModuleCopyCmd|ModuleCopyCmd|
|&emsp;&emsp;id|源模板id||true|integer(int64)||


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


## 新增模版


**接口地址**:`/solution/module/create`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "name": "",
  "description": "",
  "categoryId": [],
  "type": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|moduleInsertCmd|ModuleInsertCmd|body|true|ModuleInsertCmd|ModuleInsertCmd|
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;description|描述||false|string||
|&emsp;&emsp;categoryId|分类id||true|array|integer(int64)|
|&emsp;&emsp;type|模板类型：write（撰写）或 audit（审核）,可用值:WRITE,AUDIT||true|string||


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


## 新增审核模版


**接口地址**:`/solution/module/create/audit`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "name": "",
  "description": "",
  "categoryId": [],
  "content": "",
  "fileName": []
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|moduleAuditInsertCmd|ModuleAuditInsertCmd|body|true|ModuleAuditInsertCmd|ModuleAuditInsertCmd|
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;description|描述||false|string||
|&emsp;&emsp;categoryId|分类id||true|array|integer(int64)|
|&emsp;&emsp;content|审核内容描述||true|string||
|&emsp;&emsp;fileName|关联参考文件名列表||false|array|string|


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


## 新增章节


**接口地址**:`/solution/module/insert/chapter`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "id": 0,
  "chapter": {
    "level": 0,
    "sort": 0,
    "tag": "",
    "title": "",
    "ignorePositiveRule": true,
    "positiveRule": "",
    "negativeRule": "",
    "fileName": [],
    "children": [
      {
        "level": 0,
        "sort": 0,
        "tag": "",
        "title": "",
        "ignorePositiveRule": true,
        "positiveRule": "",
        "negativeRule": "",
        "fileName": [],
        "children": [
          {}
        ]
      }
    ]
  }
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|moduleInsertChapterCmd|ModuleInsertChapterCmd|body|true|ModuleInsertChapterCmd|ModuleInsertChapterCmd|
|&emsp;&emsp;id|模板id||true|integer(int64)||
|&emsp;&emsp;chapter|||true|ModuleChapterContentCmd|ModuleChapterContentCmd|
|&emsp;&emsp;&emsp;&emsp;level|标题层级，从 0 起||true|integer(int32)||
|&emsp;&emsp;&emsp;&emsp;sort|标题顺序从0开始，总体要求 就是0||true|integer(int32)||
|&emsp;&emsp;&emsp;&emsp;tag|标题标签，如 h1、h2||true|string||
|&emsp;&emsp;&emsp;&emsp;title|章节标题||true|string||
|&emsp;&emsp;&emsp;&emsp;ignorePositiveRule|是否忽略正向撰写规则||false|boolean||
|&emsp;&emsp;&emsp;&emsp;positiveRule|正向撰写规则（应写什么）||false|string||
|&emsp;&emsp;&emsp;&emsp;negativeRule|反向撰写规则（不要写什么）||false|string||
|&emsp;&emsp;&emsp;&emsp;fileName|关联参考文件名列表||false|array|string|
|&emsp;&emsp;&emsp;&emsp;children|子节点||false|array|ModuleChapterContentCmd|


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


## 修改模版


**接口地址**:`/solution/module/modify`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "name": "",
  "description": "",
  "categoryId": [],
  "type": "",
  "id": 0
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|moduleModifyCmd|ModuleModifyCmd|body|true|ModuleModifyCmd|ModuleModifyCmd|
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;description|描述||false|string||
|&emsp;&emsp;categoryId|分类id||true|array|integer(int64)|
|&emsp;&emsp;type|模板类型：write（撰写）或 audit（审核）,可用值:WRITE,AUDIT||true|string||
|&emsp;&emsp;id|模板id||true|integer(int64)||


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


## 修改审核模版


**接口地址**:`/solution/module/modify/audit`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "name": "",
  "description": "",
  "categoryId": [],
  "content": "",
  "fileName": [],
  "id": 0
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|moduleAuditModifyCmd|ModuleAuditModifyCmd|body|true|ModuleAuditModifyCmd|ModuleAuditModifyCmd|
|&emsp;&emsp;name|名称||true|string||
|&emsp;&emsp;description|描述||false|string||
|&emsp;&emsp;categoryId|分类id||true|array|integer(int64)|
|&emsp;&emsp;content|审核内容描述||true|string||
|&emsp;&emsp;fileName|关联参考文件名列表||false|array|string|
|&emsp;&emsp;id|模板id||true|integer(int64)||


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


## 修改章节


**接口地址**:`/solution/module/modify/chapter`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "id": 0,
  "chapter": {
    "level": 0,
    "sort": 0,
    "tag": "",
    "title": "",
    "ignorePositiveRule": true,
    "positiveRule": "",
    "negativeRule": "",
    "fileName": [],
    "children": [
      {
        "level": 0,
        "sort": 0,
        "tag": "",
        "title": "",
        "ignorePositiveRule": true,
        "positiveRule": "",
        "negativeRule": "",
        "fileName": [],
        "children": [
          {}
        ]
      }
    ]
  },
  "chapterId": 0
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|moduleModifyChapterCmd|ModuleModifyChapterCmd|body|true|ModuleModifyChapterCmd|ModuleModifyChapterCmd|
|&emsp;&emsp;id|模板id||true|integer(int64)||
|&emsp;&emsp;chapter|||true|ModuleChapterContentCmd|ModuleChapterContentCmd|
|&emsp;&emsp;&emsp;&emsp;level|标题层级，从 0 起||true|integer(int32)||
|&emsp;&emsp;&emsp;&emsp;sort|标题顺序从0开始，总体要求 就是0||true|integer(int32)||
|&emsp;&emsp;&emsp;&emsp;tag|标题标签，如 h1、h2||true|string||
|&emsp;&emsp;&emsp;&emsp;title|章节标题||true|string||
|&emsp;&emsp;&emsp;&emsp;ignorePositiveRule|是否忽略正向撰写规则||false|boolean||
|&emsp;&emsp;&emsp;&emsp;positiveRule|正向撰写规则（应写什么）||false|string||
|&emsp;&emsp;&emsp;&emsp;negativeRule|反向撰写规则（不要写什么）||false|string||
|&emsp;&emsp;&emsp;&emsp;fileName|关联参考文件名列表||false|array|string|
|&emsp;&emsp;&emsp;&emsp;children|子节点||false|array|ModuleChapterContentCmd|
|&emsp;&emsp;chapterId|章节id||true|integer(int64)||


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


## 分页查询模版


**接口地址**:`/solution/module/page`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|arg0||query|true|ModulePageQry|ModulePageQry|
|&emsp;&emsp;pageSize|||false|integer(int32)||
|&emsp;&emsp;pageIndex|||false|integer(int32)||
|&emsp;&emsp;orderBy|||false|string||
|&emsp;&emsp;orderDirection|||false|string||
|&emsp;&emsp;groupBy|||false|string||
|&emsp;&emsp;needTotalCount|||false|boolean||
|&emsp;&emsp;keyword|关键字（编码、名称、描述等模糊查询）||false|string||
|&emsp;&emsp;categoryId|分类id||false|integer(int64)||
|&emsp;&emsp;type|模板类型：write（撰写）或 audit（审核）||false|string||
|&emsp;&emsp;offset|||false|integer(int32)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|PageResultModuleCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data||array|ModuleCO|
|&emsp;&emsp;extValues||object||
|&emsp;&emsp;id|主键id|integer(int64)||
|&emsp;&emsp;name|名称|string||
|&emsp;&emsp;description|描述|string||
|&emsp;&emsp;content|内容|string||
|&emsp;&emsp;categoryId|分类id|array|integer(int64)|
|&emsp;&emsp;categoryName|分类名称|string||
|&emsp;&emsp;type|模板类型：write（撰写）或 audit（审核）,可用值:WRITE,AUDIT|string||
|&emsp;&emsp;code|模板编码|string||
|&emsp;&emsp;creator||UserCO|UserCO|
|&emsp;&emsp;&emsp;&emsp;id||integer(int64)||
|&emsp;&emsp;&emsp;&emsp;nickName||string||
|&emsp;&emsp;createdTime|创建时间|string(date-time)||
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
			"description": "",
			"content": "",
			"categoryId": [],
			"categoryName": "",
			"type": "",
			"code": "",
			"creator": {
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
	"notEmpty": true,
	"totalPages": 0
}
```


## 分页查询审核模版


**接口地址**:`/solution/module/page/audit`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|arg0||query|true|ModuleAuditPageQry|ModuleAuditPageQry|
|&emsp;&emsp;pageSize|||false|integer(int32)||
|&emsp;&emsp;pageIndex|||false|integer(int32)||
|&emsp;&emsp;orderBy|||false|string||
|&emsp;&emsp;orderDirection|||false|string||
|&emsp;&emsp;groupBy|||false|string||
|&emsp;&emsp;needTotalCount|||false|boolean||
|&emsp;&emsp;offset|||false|integer(int32)||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|PageResultModuleAuditCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data||array|ModuleAuditCO|
|&emsp;&emsp;extValues||object||
|&emsp;&emsp;id|主键id|integer(int64)||
|&emsp;&emsp;name|名称|string||
|&emsp;&emsp;description|描述|string||
|&emsp;&emsp;content|审核内容|string||
|&emsp;&emsp;categoryId|分类id|array|integer(int64)|
|&emsp;&emsp;categoryName|分类名称|string||
|&emsp;&emsp;fileName|关联参考文件名列表|array|string|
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
			"description": "",
			"content": "",
			"categoryId": [],
			"categoryName": "",
			"fileName": []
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


## 发布模版


**接口地址**:`/solution/module/publish`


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
|modulePublishCmd|ModulePublishCmd|body|true|ModulePublishCmd|ModulePublishCmd|
|&emsp;&emsp;id|模板id||true|integer(int64)||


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


## 删除模版


**接口地址**:`/solution/module/remove`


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
|moduleRemoveCmd|ModuleRemoveCmd|body|true|ModuleRemoveCmd|ModuleRemoveCmd|
|&emsp;&emsp;id|模板id||true|integer(int64)||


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


## 删除章节


**接口地址**:`/solution/module/remove/chapter`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "id": 0,
  "chapterId": 0
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|moduleRemoveChapterCmd|ModuleRemoveChapterCmd|body|true|ModuleRemoveChapterCmd|ModuleRemoveChapterCmd|
|&emsp;&emsp;id|模板id||true|integer(int64)||
|&emsp;&emsp;chapterId|章节id||true|integer(int64)||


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


## 覆盖章节


**接口地址**:`/solution/module/replace/chapter`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:


**请求示例**:


```javascript
{
  "id": 0,
  "chapters": [
    {
      "chapterId": 0,
      "sort": 0,
      "chapter": {
        "level": 0,
        "sort": 0,
        "tag": "",
        "title": "",
        "ignorePositiveRule": true,
        "positiveRule": "",
        "negativeRule": "",
        "fileName": [],
        "children": [
          {
            "level": 0,
            "sort": 0,
            "tag": "",
            "title": "",
            "ignorePositiveRule": true,
            "positiveRule": "",
            "negativeRule": "",
            "fileName": [],
            "children": [
              {}
            ]
          }
        ]
      }
    }
  ]
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|moduleReplaceChapterCmd|ModuleReplaceChapterCmd|body|true|ModuleReplaceChapterCmd|ModuleReplaceChapterCmd|
|&emsp;&emsp;id|模板id||true|integer(int64)||
|&emsp;&emsp;chapters|覆盖后的章节列表||true|array|ModuleReplaceChapterItemCmd|
|&emsp;&emsp;&emsp;&emsp;chapterId|章节id；新增章节可不传||false|integer(int64)||
|&emsp;&emsp;&emsp;&emsp;sort|章节排序，同级 level 下不重复||true|integer(int32)||
|&emsp;&emsp;&emsp;&emsp;chapter|||true|ModuleChapterContentCmd|ModuleChapterContentCmd|
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;level|标题层级，从 0 起||true|integer(int32)||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;sort|标题顺序从0开始，总体要求 就是0||true|integer(int32)||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;tag|标题标签，如 h1、h2||true|string||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;title|章节标题||true|string||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;ignorePositiveRule|是否忽略正向撰写规则||false|boolean||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;positiveRule|正向撰写规则（应写什么）||false|string||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;negativeRule|反向撰写规则（不要写什么）||false|string||
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;fileName|关联参考文件名列表||false|array|string|
|&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;children|子节点||false|array|ModuleChapterContentCmd|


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


# 解决方案正文局部扩写


## 创建短生命周期扩写 session


**接口地址**:`/solution/solution/expansion/sessions`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>后端不维护全文；前端连续扩写时应基于已替换后的编辑器内容重新截取上下文。</p>



**请求参数**:


暂无


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|ResultSolutionExpansionCreateSessionCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data||SolutionExpansionCreateSessionCO|SolutionExpansionCreateSessionCO|
|&emsp;&emsp;sessionId|扩写会话ID|string||
|&emsp;&emsp;createdAt|创建时间|string(date-time)||


**响应示例**:
```javascript
{
	"successful": true,
	"code": 0,
	"message": "",
	"timestamp": 0,
	"data": {
		"sessionId": "",
		"createdAt": ""
	}
}
```


## 关闭 session 并释放内存和 SSE 连接


**接口地址**:`/solution/solution/expansion/sessions/{sessionId}`


**请求方式**:`DELETE`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|sessionId||path|true|string||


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


## 中断当前扩写任务


**接口地址**:`/solution/solution/expansion/sessions/{sessionId}/abort`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|sessionId||path|true|string||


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


## 订阅正文扩写 SSE 事件


**接口地址**:`/solution/solution/expansion/sessions/{sessionId}/events`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:<p>事件包括 connected、task_started、delta、task_complete、task_error、task_abort_requested、task_aborted、session_closed。</p>



**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|sessionId||path|true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|SseEmitter|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|timeout||integer(int64)|integer(int64)|


**响应示例**:
```javascript
{
	"timeout": 0
}
```


## 查询扩写 session 状态


**接口地址**:`/solution/solution/expansion/sessions/{sessionId}/status`


**请求方式**:`GET`


**请求数据类型**:`application/x-www-form-urlencoded`


**响应数据类型**:`*/*`


**接口描述**:


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|sessionId||path|true|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|ResultSolutionExpansionStatusCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data||SolutionExpansionStatusCO|SolutionExpansionStatusCO|
|&emsp;&emsp;sessionId|扩写会话ID|string||
|&emsp;&emsp;running|是否运行中|boolean||
|&emsp;&emsp;currentTaskId|当前任务ID|string||
|&emsp;&emsp;aborted|当前任务是否已请求中断|boolean||


**响应示例**:
```javascript
{
	"successful": true,
	"code": 0,
	"message": "",
	"timestamp": 0,
	"data": {
		"sessionId": "",
		"running": true,
		"currentTaskId": "",
		"aborted": true
	}
}
```


## 提交一次局部扩写


**接口地址**:`/solution/solution/expansion/sessions/{sessionId}/tasks`


**请求方式**:`POST`


**请求数据类型**:`application/x-www-form-urlencoded,application/json`


**响应数据类型**:`*/*`


**接口描述**:<p>beforeText/afterText 仅为参考上下文，建议前后各约 20 行；保存整篇正文仍调用 /solution/modify/content。扩写内部 prompt 来自 Nacos markdown-agent-internal 的 template 字段。</p>



**请求示例**:


```javascript
{
  "solutionId": 0,
  "fileName": "",
  "startLine": 0,
  "endLine": 0,
  "headingPath": [],
  "beforeText": "",
  "selectedText": "",
  "afterText": "",
  "instruction": ""
}
```


**请求参数**:


| 参数名称 | 参数说明 | 请求类型    | 是否必须 | 数据类型 | schema |
| -------- | -------- | ----- | -------- | -------- | ------ |
|sessionId||path|true|string||
|solutionExpansionTaskCmd|SolutionExpansionTaskCmd|body|true|SolutionExpansionTaskCmd|SolutionExpansionTaskCmd|
|&emsp;&emsp;solutionId|方案ID||false|integer(int64)||
|&emsp;&emsp;fileName|文件名||false|string||
|&emsp;&emsp;startLine|选区起始行||false|integer(int32)||
|&emsp;&emsp;endLine|选区结束行||false|integer(int32)||
|&emsp;&emsp;headingPath|当前标题路径||false|array|string|
|&emsp;&emsp;beforeText|选区前文 Markdown，由前端按当前编辑器状态截取||false|string||
|&emsp;&emsp;selectedText|当前选中 Markdown||false|string||
|&emsp;&emsp;afterText|选区后文 Markdown，由前端按当前编辑器状态截取||false|string||
|&emsp;&emsp;instruction|扩写指令；为空时使用自然扩写||false|string||


**响应状态**:


| 状态码 | 说明 | schema |
| -------- | -------- | ----- | 
|200|OK|ResultSolutionExpansionTaskCO|


**响应参数**:


| 参数名称 | 参数说明 | 类型 | schema |
| -------- | -------- | ----- |----- | 
|successful|是否成功|boolean||
|code|消息ID|integer(int32)|integer(int32)|
|message|消息内容|string||
|timestamp|时间戳|integer(int64)|integer(int64)|
|data||SolutionExpansionTaskCO|SolutionExpansionTaskCO|
|&emsp;&emsp;taskId|任务ID|string||
|&emsp;&emsp;running|是否运行中|boolean||


**响应示例**:
```javascript
{
	"successful": true,
	"code": 0,
	"message": "",
	"timestamp": 0,
	"data": {
		"taskId": "",
		"running": true
	}
}
```