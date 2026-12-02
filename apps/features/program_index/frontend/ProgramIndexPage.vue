<script setup lang="ts">
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue';
import { AppWindow, ChevronLeft, ChevronRight, Folder, Folders, ListFilter, Pencil, RefreshCw, ScanLine, Search, Settings2, Square, Tag, X } from '@lucide/vue';
import { errorMessage, type LimitedHost } from '../../../framework/module-sdk/src/index';
import ScopeDialog from './ScopeDialog.vue';
import { confirmOnEnter } from './keyboard';
import { sourceLabels, type IndexState, type Program, type QueryResult } from './types';

const props = defineProps<{ host: LimitedHost }>();
const state = ref<IndexState | null>(null);
const results = ref<QueryResult | null>(null);
const stateError = ref('');
const queryError = ref('');
const actionPending = ref(false);
const querying = ref(false);
const keyword = ref('');
const source = ref('');
const category = ref('');
const page = ref(1);
const pageSize = 12;
const pages = computed(() => Math.max(1, Math.ceil((results.value?.total ?? 0) / pageSize)));
const filtered = computed(() => Boolean(keyword.value.trim() || source.value || category.value));
const scanning = computed(() => state.value?.scan.status === 'running' || state.value?.scan.status === 'cancelling');
const scopeOpen = ref(false);
const saving = ref(false);
const dialogError = ref('');
const editing = ref<Program | null>(null);
const categoryInput = ref('');
const categoryDialog = ref<HTMLDialogElement>();
const categories = computed(() => (results.value?.categories ?? []).filter(item => item.count > 0 || item.name === category.value));
const updated = computed(() => state.value?.updatedAt
  ? new Date(state.value.updatedAt).toLocaleString('zh-CN', { month: 'numeric', day: 'numeric', hour: '2-digit', minute: '2-digit' }) : '');

let querySequence = 0;
let stateSequence = 0;
let pollTimer: ReturnType<typeof setTimeout>;
let searchTimer: ReturnType<typeof setTimeout>;

async function query() {
  clearTimeout(searchTimer);
  const sequence = ++querySequence;
  querying.value = true;
  queryError.value = '';
  try {
    const result = await props.host.callWorker<QueryResult>('programs.query', {
      search: keyword.value.trim(), category: category.value, source: source.value,
      offset: (page.value - 1) * pageSize, limit: pageSize,
    });
    if (sequence !== querySequence) return;
    const lastPage = Math.max(1, Math.ceil(result.total / pageSize));
    if (page.value > lastPage) {
      page.value = lastPage;
      await query();
    } else {
      results.value = result;
    }
  } catch (error) {
    if (sequence === querySequence) queryError.value = errorMessage(error);
  } finally {
    if (sequence === querySequence) querying.value = false;
  }
}

async function readState(method = 'programs.state') {
  clearTimeout(pollTimer);
  const sequence = ++stateSequence;
  try {
    const next = await props.host.callWorker<IndexState>(method);
    if (sequence !== stateSequence) return;
    const previous = state.value;
    state.value = next;
    stateError.value = '';
    if (!previous || previous.updatedAt !== next.updatedAt || (previous.scan.status !== 'completed' && next.scan.status === 'completed')) void query();
    if (scanning.value) pollTimer = setTimeout(() => void readState(), 550);
  } catch (error) {
    if (sequence === stateSequence) stateError.value = errorMessage(error);
  }
}

async function scanAction() {
  actionPending.value = true;
  try {
    await readState(scanning.value ? 'programs.cancel' : 'programs.scan');
  } finally {
    actionPending.value = false;
  }
}

watch([keyword, category, source], () => {
  clearTimeout(searchTimer);
  querySequence++;
  querying.value = true;
  page.value = 1;
  searchTimer = setTimeout(() => void query(), 150);
});

function goToPage(number: number) {
  page.value = number;
  void query();
}

function resetFilters() {
  keyword.value = '';
  category.value = '';
  source.value = '';
}

function displaySources(sources: string[]) {
  return sources.map(sourceId => sourceLabels[sourceId] ?? sourceId).join(' · ');
}

function openScope() {
  dialogError.value = '';
  scopeOpen.value = true;
}

async function saveRoots(roots: string[]) {
  if (saving.value) return;
  saving.value = true;
  dialogError.value = '';
  try {
    state.value = await props.host.callWorker<IndexState>('programs.roots', { roots });
    scopeOpen.value = false;
  } catch (error) {
    dialogError.value = errorMessage(error);
  } finally {
    saving.value = false;
  }
}

async function editCategory(item: Program) {
  editing.value = item;
  categoryInput.value = item.category;
  dialogError.value = '';
  await nextTick();
  categoryDialog.value?.showModal();
}

async function saveCategory(value: string | null) {
  if (!editing.value || saving.value || value === '') return;
  saving.value = true;
  dialogError.value = '';
  try {
    await props.host.callWorker('programs.categorize', { id: editing.value.id, category: value });
    editing.value = null;
    await query();
  } catch (error) {
    dialogError.value = errorMessage(error);
  } finally {
    saving.value = false;
  }
}

function confirmCategory() {
  void saveCategory(categoryInput.value.trim());
}

const scanMessage = computed(() => {
  const scan = state.value?.scan;
  if (!scan) return '';
  if (scan.status === 'cancelling') return '正在取消扫描…';
  if (scan.status === 'cancelled') return '扫描已取消，已保存的索引仍可使用。';
  if (scan.status === 'failed') return scan.error || '扫描失败，请检查扫描范围并重试。';
  if (scan.status !== 'running') return '';
  if (scan.stage === 'saving') return '正在保存索引…';
  return '正在扫描' + (sourceLabels[scan.stage] ?? '') + '，已发现 ' + scan.found.toLocaleString() + ' 项';
});

onMounted(() => void readState());
onBeforeUnmount(() => {
  stateSequence++;
  querySequence++;
  clearTimeout(pollTimer);
  clearTimeout(searchTimer);
});
</script>

<template>
  <main class="program-index">
    <header class="index-header">
      <div class="index-heading">
        <span class="heading-symbol" aria-hidden="true"><Folders :size="25" /></span>
        <div><h1>程序索引</h1><p>{{ updated ? '上次更新 ' + updated : '本机 Windows 应用与便携程序' }}</p></div>
      </div>
      <div class="header-actions">
        <button class="button button-secondary" :disabled="!state || scanning || actionPending || !!stateError" @click="openScope"><Settings2 :size="16" />扫描范围</button>
        <button class="button button-primary" :disabled="!state || actionPending || !!stateError || state.scan.status === 'cancelling'" @click="scanAction">
          <component :is="scanning ? Square : ScanLine" :size="16" />{{ scanning ? '取消扫描' : (updated ? '刷新索引' : '扫描程序') }}
        </button>
      </div>
    </header>
    <div v-if="stateError" class="index-notice alert-error" role="alert">
      <span>无法确认索引状态。{{ stateError }}</span><button class="text-button" @click="readState()">重试</button>
    </div>
    <div v-else-if="scanMessage" class="index-notice" :class="{ 'alert-error': state?.scan.status === 'failed' }" role="status">
      <RefreshCw v-if="scanning" :size="15" class="scan-spinner" />{{ scanMessage }}
    </div>
    <details v-if="state?.warnings.length" class="index-warnings">
      <summary>扫描提示（{{ state.warnings.length }}）</summary>
      <ul><li v-for="(warning, i) in state.warnings" :key="i">{{ warning }}</li></ul>
    </details>
    <div class="index-workspace">
      <aside class="category-panel" aria-label="按分类浏览">
        <h2><ListFilter :size="16" />分类</h2>
        <button class="category-filter" :aria-pressed="!category" @click="category = ''">
          <Folders :size="16" /><span>全部程序</span><small>{{ state?.count.toLocaleString() ?? '—' }}</small>
        </button>
        <button v-for="item in categories" :key="item.name" class="category-filter" :aria-pressed="category === item.name" @click="category = item.name">
          <Folder :size="15" /><span>{{ item.name }}</span><small>{{ item.count.toLocaleString() }}</small>
        </button>
      </aside>
      <section class="program-panel" aria-labelledby="program-list-title">
        <div class="list-heading">
          <h2 id="program-list-title">{{ category || '全部程序' }}</h2>
          <span v-if="results && !queryError && !querying">{{ results.total.toLocaleString() }} 项</span>
        </div>
        <div class="index-toolbar">
          <label class="search-box"><Search :size="17" aria-hidden="true" /><input v-model="keyword" type="search" aria-label="搜索程序名称或路径" placeholder="搜索程序名称或路径" maxlength="128" /></label>
          <select v-model="source" class="index-select" aria-label="按来源筛选"><option value="">全部来源</option>
            <option v-for="(label, id) in sourceLabels" :key="id" :value="id">{{ label }}</option>
          </select>
        </div>
        <div v-if="queryError" class="index-notice alert-error" role="alert">
          <span>读取列表失败。{{ queryError }}</span><button class="text-button" @click="query">重试</button>
        </div>
        <div v-else-if="(!state || !results) && !stateError" class="index-empty" role="status">正在读取索引…</div>
        <template v-else-if="results">
          <div v-if="results.items.length" class="program-list" :aria-busy="querying">
            <article v-for="item in results.items" :key="item.id" class="program-row">
              <AppWindow class="program-icon" :size="18" aria-hidden="true" />
              <div class="program-info">
                <h3>{{ item.name }}</h3>
                <p class="program-path" dir="auto" :title="item.target">{{ item.target }}</p>
                <span class="program-sources">{{ displaySources(item.sources) }}</span>
              </div>
              <button class="category-tag" :aria-label="'更改 ' + item.name + ' 的分类，当前为' + item.category" @click="editCategory(item)">
                <Tag :size="13" /><span>{{ item.category }}</span><Pencil :size="12" aria-hidden="true" />
              </button>
            </article>
          </div>
          <div v-else-if="!querying" class="index-empty">
            <component :is="filtered ? Search : Folders" :size="32" aria-hidden="true" />
            <h3>{{ filtered ? '没有匹配的程序' : updated ? '扫描范围内未发现程序' : '尚未建立程序索引' }}</h3>
            <button v-if="filtered" class="text-button" @click="resetFilters">清除筛选</button>
            <p v-else>{{ updated ? '调整扫描范围后，可以再次刷新索引。' : '点击「扫描程序」收集 Windows 应用。便携程序可在「扫描范围」中添加目录。' }}</p>
          </div>
          <nav v-if="pages > 1" class="page-controls" aria-label="程序列表分页">
            <span>第 {{ page }} / {{ pages }} 页</span>
            <button class="icon-button" aria-label="上一页" :disabled="page <= 1 || querying" @click="goToPage(page - 1)"><ChevronLeft :size="17" /></button>
            <button class="icon-button" aria-label="下一页" :disabled="page >= pages || querying" @click="goToPage(page + 1)"><ChevronRight :size="17" /></button>
          </nav>
        </template>
      </section>
    </div>
    <ScopeDialog v-if="scopeOpen && state" :roots="state.roots" :drives="state.fixedDrives" :saving="saving" :error="dialogError" @close="scopeOpen = false" @save="saveRoots" />
    <dialog v-if="editing" ref="categoryDialog" class="index-dialog" aria-labelledby="category-title" @cancel.prevent="!saving && (editing = null)">
      <div class="dialog-heading"><h2 id="category-title">更改分类</h2>
        <button class="icon-button" aria-label="关闭分类编辑" :disabled="saving" @click="editing = null"><X :size="18" /></button>
      </div>
      <p class="editing-program">{{ editing.name }}</p>
      <div class="category-editor">
        <label class="field-label" for="new-category">分类名称</label>
        <input id="new-category" v-model="categoryInput" class="index-input" list="known-categories" autocomplete="off" maxlength="32" autofocus placeholder="选择已有分类，或输入新分类" :disabled="saving" @keydown.enter="confirmOnEnter($event, confirmCategory)" />
        <datalist id="known-categories"><option v-for="item in results?.categories" :key="item.name" :value="item.name" /></datalist>
        <p class="field-hint">{{ editing.manual ? '此程序使用手动分类。' : '此程序当前使用自动分类。' }}手动分类会在下次扫描时保留。</p>
        <p v-if="dialogError" class="alert alert-error" role="alert">{{ dialogError }}</p>
        <footer class="dialog-actions">
          <button v-if="editing.manual" class="text-button" type="button" :disabled="saving" @click="saveCategory(null)">恢复自动分类</button>
          <button class="button button-primary" type="button" :disabled="saving || !categoryInput.trim()" @click="confirmCategory">{{ saving ? '正在保存…' : '保存分类' }}</button>
        </footer>
      </div>
    </dialog>
  </main>
</template>
