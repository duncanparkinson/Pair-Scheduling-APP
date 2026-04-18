// Requires `make dev` running (needs /auth/test-login/, /auth/test-tag/, gated on DEBUG).

describe("Trainee tag filter", () => {
  const traineeEmail = "tag-filter-e2e@example.com";
  const pythonSlot = "2026-04-24T10:00:00Z";
  const javaSlot = "2026-04-25T11:00:00Z";

  beforeEach(() => {
    cy.loginAsTestUser({
      email: traineeEmail,
      name: "Tag Filter E2E",
      role: "trainee",
    });
    cy.clearSlotRules();

    cy.seedTag({ name: "Python", category: "language" }).then((python) => {
      cy.seedTag({ name: "Java", category: "language" }).then((java) => {
        cy.seedSlotRule({ start_time: pythonSlot, tags: [python.id] });
        cy.seedSlotRule({ start_time: javaSlot, tags: [java.id] });
      });
    });
  });

  it("renders a chip per tag present in available slots", () => {
    cy.visit("/trainee-booking");
    cy.contains("button", "Python").should("be.visible");
    cy.contains("button", "Java").should("be.visible");
  });

  it("narrows available dates when a tag chip is selected", () => {
    cy.visit("/trainee-booking");

    cy.contains("button", "Python").click();

    cy.contains(".cal-day-available", "24").should("exist");
    cy.contains(".cal-day-available", "25").should("not.exist");
  });

  it("restores all dates when the chip is cleared", () => {
    cy.visit("/trainee-booking");

    cy.contains("button", "Python").click();
    cy.contains("button", "Python").click();

    cy.contains(".cal-day-available", "24").should("exist");
    cy.contains(".cal-day-available", "25").should("exist");
  });
});
