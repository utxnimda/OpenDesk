<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue';
import { errorMessage, type HostAdapter } from '../core/host';

type Provider = 'api' | 'cursor' | 'codex';
interface AISettings {
  provider: Provider; baseUrl: string; model: string; hasKey: boolean; configured: boolean;
  available: {cursor: boolean; codex: boolean};
  agentDirectories: {cursor: string; codex: string};
}
const props = defineProps<{host: HostAdapter}>();
const current = ref<AISettings>();
const provider = ref<Provider>('api');
const baseUrl = ref('');
const model = ref('');
const key = ref('');
const directories = ref({cursor: '', codex: ''});
const busy = ref(false);
const error = ref('');
const feedback = ref('');
const keepsKey = computed(() => current.value?.hasKey && baseUrl.value.trim() === current.value.baseUrl);
const canSave = computed(() => !!current.value && !busy.value && (provider.value !== 'api' ||
  (!!model.value.trim() && !!baseUrl.value.trim() && (!!key.value.trim() || keepsKey.value))));
watch(baseUrl, () => { key.value = ''; }, {flush: 'sync'});
watch([provider, baseUrl, model, key, directories], () => { feedback.value = ''; }, {deep: true, flush: 'sync'});

function fill(value: AISettings) {
  current.value = value;
  provider.value = value.provider;
  baseUrl.value = value.baseUrl;
  model.value = value.model;
  directories.value = {...value.agentDirectories};
  key.value = '';
}
async function read() {
  if (!props.host.available || busy.value) return;
  busy.value = true;
  error.value = '';
  feedback.value = '';
  try { fill(await props.host.callWorker<AISettings>('ai.settings.get', {})); }
  catch (cause) { error.value = errorMessage(cause); }
  finally { busy.value = false; }
}
async function save() {
  if (!canSave.value) return;
  busy.value = true;
  error.value = '';
  feedback.value = '';
  const params: Record<string, string> = {provider: provider.value};
  if (provider.value === 'api') {
    params.baseUrl = baseUrl.value.trim();
    params.model = model.value.trim();
    if (key.value.trim()) params.apiKey = key.value.trim();
  } else params.directory = directories.value[provider.value].trim();
  try {
    const result = await props.host.callWorker<AISettings>('ai.settings.save', params);
    current.value = result;
    if (result.provider === 'api') {
      baseUrl.value = result.baseUrl;
      model.value = result.model;
      key.value = '';
    } else directories.value[result.provider] = result.agentDirectories[result.provider];
    feedback.value = result.configured ? '通用 AI 连接已保存。' : '连接选择已保存，客户端尚不可用。请核对安装目录。';
  } catch (cause) { error.value = errorMessage(cause); }
  finally { busy.value = false; }
}
onMounted(read);
</script>

<template>
  <section class="panel ai-settings">
    <div class="panel-heading"><h3>通用 AI</h3><button v-if="host.available" class="button button-secondary button-small" :disabled="busy" @click="read">重新读取</button></div>
    <p class="panel-description">AI 工作台和使用通用 AI 的页签共用此连接。保存后，从下一次请求起生效。</p>
    <p v-if="!host.available" class="inline-note">请在 OpenDesk 桌面应用中配置模型连接。</p>
    <p v-else-if="busy && !current" role="status">正在读取连接…</p>
    <form v-if="current" @submit.prevent="save">
      <label>连接方式<select v-model="provider" :disabled="busy"><option value="api">OpenAI 兼容 API</option><option value="cursor">Cursor ACP</option><option value="codex">Codex ACP</option></select></label>
      <template v-if="provider === 'api'">
        <label>API 基础地址<input v-model="baseUrl" type="url" required :disabled="busy" placeholder="https://api.openai.com/v1" spellcheck="false" /></label>
        <label>模型 ID<input v-model="model" required maxlength="256" :disabled="busy" spellcheck="false" placeholder="服务商提供的文本模型 ID" /></label>
        <label>API Key<input v-model="key" type="password" autocomplete="new-password" maxlength="8192" :required="!keepsKey" :disabled="busy" :placeholder="keepsKey ? '已保存，留空沿用' : '填写此地址的密钥'" /></label>
      </template>
      <template v-else>
        <label>客户端安装目录<input v-model="directories[provider]" :disabled="busy" placeholder="留空自动查找，或输入本机绝对目录" spellcheck="false" /></label>
        <p class="inline-note">{{ directories[provider] !== current.agentDirectories[provider] ? '保存时检查新的安装目录。' : current.available[provider] ? '已找到本机客户端。首次使用前请在客户端完成登录。' : '未找到客户端。请先安装并登录，或填写已有客户端的安装目录。' }}</p>
      </template>
      <button class="button button-primary" type="submit" :disabled="!canSave">保存 AI 连接</button>
    </form>
    <p v-if="error" class="alert alert-error" role="alert">{{ error }}</p>
    <p v-if="feedback" class="alert alert-success" role="status">{{ feedback }}</p>
  </section>
</template>

<style scoped>
.ai-settings form { max-width: 520px; display: grid; gap: 12px; }
.ai-settings label { display: grid; gap: 6px; font-weight: 550; }
.ai-settings :is(input, select) { width: 100%; padding: 8px 10px; font: inherit; font-weight: 400; color: var(--text); border: 1px solid var(--control-border); border-radius: 6px; background: var(--surface-soft); }
.ai-settings form button { justify-self: start; }
</style>
