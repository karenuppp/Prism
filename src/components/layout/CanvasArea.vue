<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue';

const iframeRef = ref<HTMLIFrameElement | null>(null);
const handleMessage = (event: MessageEvent) => {
  if (!event.data) return;
  try {
    const msg = JSON.parse(event.data);
    if (msg.event === 'init') {
      console.log('Draw.io 初始化完成！');
    }
  } catch (e) {
    return;
  }
};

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


