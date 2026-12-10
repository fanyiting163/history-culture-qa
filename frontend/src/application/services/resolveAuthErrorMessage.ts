import axios from 'axios'

type ApiValidationItem = {
  type?: string
  loc?: Array<string | number>
  msg?: string
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null
}

function readValidationItem(value: unknown): ApiValidationItem | null {
  if (!isRecord(value)) {
    return null
  }
  const loc = Array.isArray(value.loc)
    ? value.loc.filter((item): item is string | number => typeof item === 'string' || typeof item === 'number')
    : undefined
  return {
    type: typeof value.type === 'string' ? value.type : undefined,
    msg: typeof value.msg === 'string' ? value.msg : undefined,
    loc,
  }
}

function translateValidationItem(item: ApiValidationItem): string {
  const field = String(item.loc?.[item.loc.length - 1] ?? '')
  if (item.type === 'string_too_short' && field === 'password') {
    return '密码至少 8 位'
  }
  if (typeof item.msg === 'string') {
    return item.msg
  }
  return '请求失败，请稍后重试'
}

export function isUnauthorizedError(error: unknown): boolean {
  return axios.isAxiosError(error) && error.response?.status === 401
}

/** 把认证接口错误转成页面可展示的中文。 */
export function resolveAuthErrorMessage(error: unknown): string {
  if (!axios.isAxiosError(error)) {
    return '请求失败，请稍后重试'
  }
  const detail = error.response?.data?.detail
  if (typeof detail === 'string') {
    return detail
  }
  if (Array.isArray(detail) && detail.length > 0) {
    const item = readValidationItem(detail[0])
    if (item) {
      return translateValidationItem(item)
    }
  }
  return '请求失败，请稍后重试'
}
