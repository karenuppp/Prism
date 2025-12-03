<script setup lang="ts">
import { ref, onMounted, onUnmounted, watch } from 'vue';
import { useAppStore } from '../../stores/appStore';

const store = useAppStore();
const iframeRef = ref<HTMLIFrameElement | null>(null);

const handleMessage = (event: MessageEvent) => {
  if (!event.data) return;
  try {
    const msg = JSON.parse(event.data);
    if (msg.event === 'init') {
      console.log('Draw.io 初始化完成！');
    } else if (msg.event === 'autosave' || msg.event === 'save') {
      if (msg.xml) {
        store.generatedCode = msg.xml;
        console.log('图表已同步到Store');
      }
    }
  } catch (e) {
    return;
  }
};

watch(() => store.applyVersion, () => {
  const newXml = store.generatedCode;
  if (newXml && iframeRef.value && iframeRef.value.contentWindow) {
    iframeRef.value.contentWindow.postMessage(JSON.stringify({
      action: 'load',
      xml: newXml,
      autosave: 1
    }), '*');
  }
});

onMounted(() => {
  window.addEventListener('message', handleMessage);
});
onUnmounted(() => {
  window.removeEventListener('message', handleMessage);
});
</script>

<template>
  <main class="flex-1 flex flex-col h-full overflow-hidden relative bg-white">
    <iframe
      ref="iframeRef"
      src="https://embed.diagrams.net/?embed=1&spin=1&proto=json"
      class="w-full h-full border-0"
      title="Draw.io Editor"
    ></iframe>
  </main>
</template>
