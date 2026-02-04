
<script setup>
import OperadorasTable from "./components/OperadorasTable.vue";
import DespesasPorUF from "./components/DespesasPorUF.vue";
</script>

<template>
  <main>
    <h1>API ANS – Teste Técnico</h1>

    <OperadorasTable />

    <hr />

    <DespesasPorUF />
  </main>
</template>

<style>
main {
  max-width: 1000px;
  margin: auto;
  padding: 20px;
  font-family: Arial, sans-serif;
}
h1 {
  margin-bottom: 20px;
}
hr {
  margin: 40px 0;
}
</style>
