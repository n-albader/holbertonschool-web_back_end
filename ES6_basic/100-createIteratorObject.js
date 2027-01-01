export default function* createIteratorObject(report) {
  for (const employees of Object.values(report.allEmployees)) {
    yield* employees;
  }
}
