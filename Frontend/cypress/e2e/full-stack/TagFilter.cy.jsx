// Requires `make dev` running (needs DEBUG-gated /auth/test-* endpoints).

describe("Trainee tag filter", () => {
  const traineeEmail = "tag-filter-trainee@example.com";
  const v1Email = "tag-filter-v1@example.com";
  const v2Email = "tag-filter-v2@example.com";
  const pythonSlot = "2026-04-24T10:00:00Z";
  const javaSlot = "2026-04-25T11:00:00Z";

  const seedVolunteerWithTag = (email, name, tag, start_time) => {
    cy.loginAsTestUser({ email, name, role: "volunteer" });
    cy.clearSlotRules();
    cy.setUserTags({ email, tagIds: [tag.id] });
    cy.seedSlotRule({ start_time });
  };

  beforeEach(() => {
    cy.seedTag({ name: "Python", category: "language" }).then((python) => {
      cy.seedTag({ name: "Java", category: "language" }).then((java) => {
        seedVolunteerWithTag(v1Email, "Volunteer 1", python, pythonSlot);
        seedVolunteerWithTag(v2Email, "Volunteer 2", java, javaSlot);
        cy.loginAsTestUser({
          email: traineeEmail,
          name: "Tag Filter Trainee",
          role: "trainee",
        });
      });
    });
  });

  it("renders a chip per tag present on the volunteers with slots", () => {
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
